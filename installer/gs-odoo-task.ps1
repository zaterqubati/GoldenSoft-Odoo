<#
 Golden Soft - database step, run as SYSTEM (the account of the Odoo service) by gs-setup.ps1.
 New database: Arabic, Yemen, Golden Soft restaurant, restaurant name, admin password.
 Existing database: update the Golden Soft modules.
#>
param([string]$Root, [string]$Database = "restaurant", [string]$ParamsFile, [string]$Log, [string]$Done)
$code = 1
try {
    Start-Transcript -Path $Log -Force | Out-Null
    $ErrorActionPreference = "Stop"
    $conf = Join-Path $Root "server\odoo.conf"
    $py = Join-Path $Root "python\python.exe"
    $bin = Join-Path $Root "server\odoo-bin"
    $c = @{}
    Get-Content $conf | ForEach-Object { if ($_ -match '^\s*(\w+)\s*=\s*(.*)$') { $c[$matches[1]] = $matches[2].Trim() } }
    function Opt($k) { $v = $c[$k]; if ($v -and $v -ne "False") { return $v } return $null }
    # use the database account of odoo.conf, never PG* variables left on the machine
    foreach ($k in "PGUSER", "PGPASSWORD", "PGHOST", "PGPORT", "PGDATABASE") { Remove-Item "env:$k" -ErrorAction SilentlyContinue }
    $env:PGUSER = if (Opt "db_user") { Opt "db_user" } else { "openpg" }
    $env:PGPASSWORD = if (Opt "db_password") { Opt "db_password" } else { "openpgpwd" }
    $env:PYTHONIOENCODING = "utf-8"
    $dbHost = if (Opt "db_host") { Opt "db_host" } else { "localhost" }
    $dbPort = if (Opt "db_port") { Opt "db_port" } else { "5432" }
    Write-Host "Odoo: $Root | database account: $($env:PGUSER) @ $($dbHost):$dbPort"
    $P = Get-Content $ParamsFile -Raw -Encoding UTF8 | ConvertFrom-Json
    $modules = @($P.modules) -join ","

    function Native([scriptblock]$b) {
        $ErrorActionPreference = "Continue"
        & $b 2>&1 | ForEach-Object { "$_" } | Write-Host
        return $LASTEXITCODE
    }

    $check = 'import sys, psycopg2' + "`n" +
             'con = psycopg2.connect(dbname="postgres", host=sys.argv[1], port=sys.argv[2])' + "`n" +
             'cur = con.cursor(); cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (sys.argv[3],))' + "`n" +
             'print("DBSTATE", "EXISTS" if cur.fetchone() else "NEW")'
    $checkFile = Join-Path (Split-Path $ParamsFile) "dbcheck.py"
    [IO.File]::WriteAllText($checkFile, $check)
    $state = ""
    for ($i = 0; $i -lt 24 -and -not $state; $i++) {
        $ErrorActionPreference = "Continue"
        $out = & $py $checkFile $dbHost $dbPort $Database 2>&1 | ForEach-Object { "$_" }
        $ErrorActionPreference = "Stop"
        $line = $out | Where-Object { $_ -like "DBSTATE *" } | Select-Object -First 1
        if ($line) { $state = $line.Split(" ")[1] } else { Write-Host "waiting for PostgreSQL ... $($out | Select-Object -Last 1)"; Start-Sleep 5 }
    }
    if (-not $state) { throw "PostgreSQL is not answering." }
    Write-Host "Database '$Database': $state"
    $odooLog = [IO.Path]::ChangeExtension($Log, ".odoo.log")
    $t0 = Get-Date
    if ($state -eq "NEW") {
        $rc = Native { & $py $bin -c $conf -d $Database -i gs_restaurant --without-demo=all --load-language=ar_001 --stop-after-init --no-http "--logfile=$odooLog" }
    } else {
        $rc = Native { & $py $bin -c $conf -d $Database -u $modules --stop-after-init --no-http "--logfile=$odooLog" }
    }
    Write-Host "odoo exit $rc in $([int]((Get-Date) - $t0).TotalSeconds)s"
    if (Test-Path $odooLog) { Get-Content $odooLog -Encoding UTF8 | Select-String -Pattern "ERROR|CRITICAL|Traceback|Golden Soft" | Select-Object -Last 25 | ForEach-Object { Write-Host "  $_" } }
    if ($rc -ne 0) { throw "Odoo stopped with code $rc" }

    if ($state -eq "NEW") {
        $pf = $ParamsFile.Replace("\", "/")
        $shell = @"
import json
P = json.load(open("$pf", encoding="utf-8"))
company = env.company
if P.get("company"):
    company.name = P["company"]
company.partner_id.country_id = env.ref("base.ye")
admin = env.ref("base.user_admin")
vals = {"lang": "ar_001", "tz": "Asia/Aden"}
if P.get("password"):
    vals["password"] = P["password"]
admin.write(vals)
env.cr.commit()
print("GSOK company set")
"@
        $shellFile = Join-Path (Split-Path $ParamsFile) "configure.py"
        [IO.File]::WriteAllText($shellFile, $shell, [Text.UTF8Encoding]::new($false))
        $ErrorActionPreference = "Continue"
        $out = Get-Content $shellFile -Raw | & $py $bin shell -c $conf -d $Database --no-http --log-level=warn 2>&1 | ForEach-Object { "$_" }
        $ErrorActionPreference = "Stop"
        $out | Select-Object -Last 15 | ForEach-Object { Write-Host "  $_" }
        if (-not ($out -match "GSOK")) { throw "Setting the restaurant name and admin password failed." }
    }
    $code = 0
} catch {
    Write-Host "[!] $($_.Exception.Message)"
    $code = 2
} finally {
    try { Stop-Transcript | Out-Null } catch {}
    Set-Content -Path $Done -Value $code
}
