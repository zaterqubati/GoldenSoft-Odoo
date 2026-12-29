<#
 Golden Soft - prepare a Windows PC as the restaurant's permanent Odoo server.
 Run once, as administrator, AFTER the database was created:
     powershell -ExecutionPolicy Bypass -File setup-server.ps1 -Database restaurant
 What it does:
   1. odoo.conf: listen on the network, one database only, hide the database manager
   2. Windows firewall: allow port 8069 on private networks
   3. Odoo service: start automatically and restart itself after a crash
   4. Daily backup at 23:30 (Odoo-compatible zip, 30 days kept)
#>
param(
    [string]$Database = "restaurant",
    [string]$BackupDir = "",
    [string]$BackupTime = "23:30",
    [int]$KeepDays = 30,
    [switch]$KeepDatabaseManager,
    [switch]$NoServiceRestart,
    [string]$ScriptDir = ""
)
$ErrorActionPreference = "Stop"

function Say($t) { Write-Host "  $t" }
$admin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $admin) { throw "Run this script as administrator." }

$root = (Get-ChildItem "C:\Program Files" -Directory | Where-Object { $_.Name -like "Odoo 20*" -and (Test-Path (Join-Path $_.FullName "server\odoo.conf")) } | Sort-Object Name | Select-Object -Last 1).FullName
if (-not $root) { throw "Odoo 20 not found in C:\Program Files." }
$conf = Join-Path $root "server\odoo.conf"
Say "Odoo: $root"

# ---------------------------------------------------------------- 1. odoo.conf
Copy-Item $conf "$conf.bak-$(Get-Date -Format yyyyMMdd-HHmmss)"
$lines = [System.Collections.Generic.List[string]](Get-Content $conf)
function Set-Opt($name, $value) {
    $i = $lines.FindIndex([Predicate[string]]{ param($l) $l -match "^\s*;?\s*$name\s*=" })
    if ($i -ge 0) { $lines[$i] = "$name = $value" } else { $lines.Add("$name = $value") }
}
function Get-Opt($name) {
    $l = $lines | Where-Object { $_ -match "^\s*$name\s*=" } | Select-Object -First 1
    if ($l) { return ($l -split "=", 2)[1].Trim() } return $null
}
Set-Opt "http_interface" "0.0.0.0"
Set-Opt "http_port" "8069"
Set-Opt "dbfilter" "^$Database`$"
Set-Opt "db_name" $Database
if (-not $KeepDatabaseManager) { Set-Opt "list_db" "False" }
$master = Get-Opt "admin_passwd"
$newMaster = $null
if (-not $master -or $master -eq "admin") {
    $newMaster = -join ((48..57) + (65..90) + (97..122) | Get-Random -Count 20 | ForEach-Object { [char]$_ })
    Set-Opt "admin_passwd" $newMaster
}
[IO.File]::WriteAllLines($conf, $lines)
# it holds the database and master passwords: administrators and the system account only
& icacls $conf /inheritance:r /grant:r "*S-1-5-32-544:(F)" "*S-1-5-18:(F)" /Q 2>&1 | Out-Null
Say "odoo.conf updated (network access, database '$Database'); readable by administrators only."

# ---------------------------------------------------------------- 2. firewall
if (-not (Get-NetFirewallRule -DisplayName "Golden Soft Odoo 8069" -ErrorAction SilentlyContinue)) {
    New-NetFirewallRule -DisplayName "Golden Soft Odoo 8069" -Direction Inbound -Protocol TCP `
        -LocalPort 8069 -Action Allow -Profile Private,Domain | Out-Null
}
Say "Firewall: port 8069 open on private networks."

# ---------------------------------------------------------------- 3. service
$svc = Get-Service | Where-Object { $_.Name -like "odoo-server-20*" } | Select-Object -First 1
if ($svc) {
    Set-Service $svc.Name -StartupType Automatic
    # PG* variables another PostgreSQL left on this PC would win over odoo.conf and stop Odoo:
    # the service gets its own, taken from odoo.conf
    $pgVars = @()
    foreach ($o in @("PGUSER", "db_user"), @("PGPASSWORD", "db_password"), @("PGHOST", "db_host"), @("PGPORT", "db_port"), @("PGDATABASE", "db_name")) {
        if ([Environment]::GetEnvironmentVariable($o[0], "Machine") -and (Get-Opt $o[1])) { $pgVars += "$($o[0])=$(Get-Opt $o[1])" }
    }
    # printing: wkhtmltopdf opens its connections ahead and may leave one idle for a few seconds
    # while a report's styles are first built; Odoo closes an idle connection after 2 s, and
    # wkhtmltopdf then waits forever (the print never comes). Give it time, and enough threads
    # for the browsers, the waiters' phones and the printing at once.
    $httpVars = @("ODOO_HTTP_SOCKET_TIMEOUT=20", "ODOO_MAX_HTTP_THREADS=48")
    $svcKey = "HKLM:\SYSTEM\CurrentControlSet\Services\$($svc.Name)\Parameters"
    if (Test-Path $svcKey) {
        New-ItemProperty $svcKey -Name AppEnvironmentExtra -PropertyType MultiString -Value @($pgVars + $httpVars) -Force | Out-Null
        if ($pgVars) { Say "PostgreSQL variables of another program found; the service uses odoo.conf instead." }
        Say "Service settings for printing reports: $($httpVars -join ', ')"
    }
    sc.exe failure $svc.Name reset= 86400 actions= restart/60000/restart/60000/restart/60000 | Out-Null
    if (-not $NoServiceRestart) { Restart-Service $svc.Name -Force }
    Say "Service $($svc.Name): automatic start, restart after a crash."
} else { Say "[!] Odoo service not found." }

# ---------------------------------------------------------------- 4. backups
if (-not $BackupDir) {
    $BackupDir = if (Test-Path "D:\") { "D:\GoldenSoft-Backups" } else { "C:\GoldenSoft-Backups" }
}
New-Item -ItemType Directory -Force -Path $BackupDir, "C:\GoldenSoft" | Out-Null
$here = if ($PSScriptRoot) { $PSScriptRoot } else { $ScriptDir }
Copy-Item (Join-Path $here "backup-goldensoft.ps1") "C:\GoldenSoft\backup-goldensoft.ps1" -Force
# run from the script's text so a script execution policy on the PC does not stop the backup
$cmd = "& ([scriptblock]::Create([IO.File]::ReadAllText('C:\GoldenSoft\backup-goldensoft.ps1'))) -Database $Database -BackupDir '$BackupDir' -KeepDays $KeepDays"
$arg = "-NoProfile -ExecutionPolicy Bypass -EncodedCommand " + [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($cmd))
$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument $arg
$trigger = New-ScheduledTaskTrigger -Daily -At $BackupTime
$principal = New-ScheduledTaskPrincipal -UserId "SYSTEM" -LogonType ServiceAccount -RunLevel Highest
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 2)
Register-ScheduledTask -TaskName "Golden Soft daily backup" -Action $action -Trigger $trigger `
    -Principal $principal -Settings $settings -Force | Out-Null
Say "Daily backup at $BackupTime into $BackupDir (kept $KeepDays days)."

# ---------------------------------------------------------------- summary
$ips = Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -notlike "127.*" -and $_.IPAddress -notlike "169.254.*" } | Select-Object -ExpandProperty IPAddress
Write-Host ""
Write-Host "================ Golden Soft server ready ================"
foreach ($ip in $ips) { Write-Host "  Registers on the network open:  http://$($ip):8069" }
if ($newMaster) {
    Write-Host ""
    Write-Host "  NEW MASTER PASSWORD (database manager / restore): $newMaster"
    Write-Host "  Write it down and keep it safe. It is also in: $conf"
}
Write-Host "  Backups: $BackupDir"
Write-Host "  Give this PC a fixed IP address in the router so the registers always find it."
Write-Host "=========================================================="
