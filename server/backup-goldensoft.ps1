<#
 Golden Soft - back up one Odoo database as an Odoo-compatible zip (dump.sql + filestore + manifest.json),
 the same format as the database manager's "Backup", so it can be restored from there.
 Old backups are deleted after -KeepDays days. Optional -CopyTo: a second folder (USB disk, network share).
#>
param(
    [string]$Database = "restaurant",
    [string]$BackupDir = "C:\GoldenSoft-Backups",
    [int]$KeepDays = 30,
    [string]$CopyTo = ""
)
$ErrorActionPreference = "Stop"
$root = (Get-ChildItem "C:\Program Files" -Directory | Where-Object { $_.Name -like "Odoo 20*" -and (Test-Path (Join-Path $_.FullName "server\odoo.conf")) } | Sort-Object Name | Select-Object -Last 1).FullName
$conf = Join-Path $root "server\odoo.conf"
$opts = @{}
foreach ($l in Get-Content $conf) { if ($l -match "^\s*([a-z_]+)\s*=\s*(.*)$") { $opts[$Matches[1]] = $Matches[2].Trim() } }

$pgdump = @("C:\Program Files\GoldenSoft\pgsql\bin\pg_dump.exe", (Join-Path $root "thirdparty\pg_dump.exe")) + @(Get-ChildItem $root, "C:\Program Files\PostgreSQL" -Recurse -Filter pg_dump.exe -ErrorAction SilentlyContinue | Sort-Object FullName -Descending | ForEach-Object FullName) |
    Where-Object { $_ -and (Test-Path $_) } | Select-Object -First 1
if (-not $pgdump) { throw "pg_dump.exe not found." }

# filestore: data_dir from odoo.conf, else the default of the account Odoo runs as (LocalSystem)
$candidates = @()
if ($opts["data_dir"]) { $candidates += $opts["data_dir"] }
$candidates += "$env:LOCALAPPDATA\OpenERP S.A.\Odoo"
$candidates += "C:\Windows\System32\config\systemprofile\AppData\Local\OpenERP S.A.\Odoo"
$candidates += "C:\Windows\ServiceProfiles\LocalService\AppData\Local\OpenERP S.A.\Odoo"
$filestore = $candidates | ForEach-Object { Join-Path $_ "filestore\$Database" } | Where-Object { Test-Path $_ } | Select-Object -First 1

$stamp = Get-Date -Format "yyyy-MM-dd_HH-mm"
$work = Join-Path $env:TEMP "gs-backup-$stamp"
New-Item -ItemType Directory -Force -Path $work, $BackupDir | Out-Null
try {
    $env:PGPASSWORD = $opts["db_password"]
    $env:PGUSER = $opts["db_user"]
    $pghost = if ($opts["db_host"] -and $opts["db_host"] -ne "False") { $opts["db_host"] } else { "localhost" }
    $pgport = if ($opts["db_port"] -and $opts["db_port"] -ne "False") { $opts["db_port"] } else { "5432" }
    & $pgdump --no-owner --format=plain --host=$pghost --port=$pgport --username=$($opts["db_user"]) `
        --file="$work\dump.sql" $Database
    if ($LASTEXITCODE -ne 0) { throw "pg_dump failed ($LASTEXITCODE)" }
    if ($filestore) { Copy-Item $filestore "$work\filestore" -Recurse } else { New-Item -ItemType Directory "$work\filestore" | Out-Null }
    @{ odoo_dump = "1"; db_name = $Database; version = "20.0"; pg_version = "";
       generated_by = "Golden Soft backup"; date = (Get-Date).ToString("s") } |
        ConvertTo-Json | Set-Content "$work\manifest.json" -Encoding UTF8
    $zip = Join-Path $BackupDir "$Database`_$stamp.zip"
    Compress-Archive -Path "$work\*" -DestinationPath $zip -Force
    "$(Get-Date -Format s) OK $zip $((Get-Item $zip).Length) bytes filestore=$([bool]$filestore)" |
        Add-Content (Join-Path $BackupDir "backup-log.txt")
    if ($CopyTo -and (Test-Path $CopyTo)) { Copy-Item $zip $CopyTo -Force }
    Get-ChildItem $BackupDir -Filter "$Database`_*.zip" | Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-$KeepDays) } | Remove-Item -Force
    Write-Host "Backup: $zip"
} catch {
    "$(Get-Date -Format s) FAILED $_" | Add-Content (Join-Path $BackupDir "backup-log.txt")
    throw
} finally {
    Remove-Item $work -Recurse -Force -ErrorAction SilentlyContinue
}
