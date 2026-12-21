<#
 Golden Soft - restore a backup zip made by backup-goldensoft.ps1 (or by Odoo's database manager).
     powershell -ExecutionPolicy Bypass -File restore-goldensoft.ps1 -Zip D:\GoldenSoft-Backups\restaurant_2026-12-18_23-30.zip
 By default it restores into the database "restaurant". If that database exists, it is NOT deleted:
 it is renamed to restaurant_before_restore_<date> so nothing is ever lost.
 Use -Database <name> to restore into another name (for checking a backup without touching the live one).
#>
param(
    [Parameter(Mandatory = $true)][string]$Zip,
    [string]$Database = "restaurant",
    [switch]$NoServiceRestart
)
$ErrorActionPreference = "Stop"
if (-not (Test-Path $Zip)) { throw "Backup not found: $Zip" }
$root = (Get-ChildItem "C:\Program Files" -Directory | Where-Object { $_.Name -like "Odoo 20*" -and (Test-Path (Join-Path $_.FullName "server\odoo.conf")) } | Sort-Object Name | Select-Object -Last 1).FullName
$conf = Join-Path $root "server\odoo.conf"
$opts = @{}
foreach ($l in Get-Content $conf) { if ($l -match "^\s*([a-z_]+)\s*=\s*(.*)$") { $opts[$Matches[1]] = $Matches[2].Trim() } }
$psql = @((Join-Path $root "thirdparty\psql.exe")) + @(Get-ChildItem $root, "C:\Program Files\PostgreSQL" -Recurse -Filter psql.exe -ErrorAction SilentlyContinue | Sort-Object FullName -Descending | ForEach-Object FullName) |
    Where-Object { $_ -and (Test-Path $_) } | Select-Object -First 1
if (-not $psql) { throw "psql.exe not found." }
$env:PGPASSWORD = $opts["db_password"]; $env:PGUSER = $opts["db_user"]
$pghost = if ($opts["db_host"] -and $opts["db_host"] -ne "False") { $opts["db_host"] } else { "localhost" }
$pgport = if ($opts["db_port"] -and $opts["db_port"] -ne "False") { $opts["db_port"] } else { "5432" }
function Sql($q, $db = "postgres") {
    $r = & $psql -h $pghost -p $pgport -U $opts["db_user"] -d $db -v ON_ERROR_STOP=1 -tAc $q
    if ($LASTEXITCODE -ne 0) { throw "psql failed: $q" }
    return $r
}

$svc = Get-Service | Where-Object { $_.Name -like "odoo-server-20*" } | Select-Object -First 1
if ($svc -and $svc.Status -eq "Running" -and -not $NoServiceRestart) { Stop-Service $svc.Name -Force; Write-Host "  Odoo stopped." }

$work = Join-Path $env:TEMP "gs-restore-$(Get-Date -Format yyyyMMddHHmmss)"
Expand-Archive $Zip -DestinationPath $work
if (-not (Test-Path "$work\dump.sql")) { throw "dump.sql missing in the backup." }

# keep the current database under another name
if ((Sql "SELECT 1 FROM pg_database WHERE datname = '$Database'") -eq "1") {
    $old = "$Database`_before_restore_$(Get-Date -Format yyyyMMdd_HHmm)"
    Sql "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = '$Database' AND pid <> pg_backend_pid()" | Out-Null
    Sql "ALTER DATABASE `"$Database`" RENAME TO `"$old`"" | Out-Null
    Write-Host "  Current database kept as: $old"
}
Sql "CREATE DATABASE `"$Database`" ENCODING 'UTF8' TEMPLATE template0" | Out-Null
& $psql -h $pghost -p $pgport -U $opts["db_user"] -d $Database -q -v ON_ERROR_STOP=1 -f "$work\dump.sql" | Out-Null
if ($LASTEXITCODE -ne 0) { throw "Restoring dump.sql failed." }

# filestore of the restored database
$base = if ($opts["data_dir"]) { $opts["data_dir"] } elseif (Test-Path "C:\Windows\System32\config\systemprofile\AppData\Local\OpenERP S.A.\Odoo") {
    "C:\Windows\System32\config\systemprofile\AppData\Local\OpenERP S.A.\Odoo" } else { "$env:LOCALAPPDATA\OpenERP S.A.\Odoo" }
$target = Join-Path $base "filestore\$Database"
if (Test-Path $target) { Rename-Item $target "$Database`_before_restore_$(Get-Date -Format yyyyMMdd_HHmmss)" }
New-Item -ItemType Directory -Force -Path (Split-Path $target) | Out-Null
if (Test-Path "$work\filestore") { Copy-Item "$work\filestore" $target -Recurse }
Remove-Item $work -Recurse -Force -ErrorAction SilentlyContinue

if ($svc -and -not $NoServiceRestart) { Start-Service $svc.Name; Write-Host "  Odoo started." }
Write-Host "  Restored $Zip into database '$Database'."
