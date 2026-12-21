<#
 Golden Soft - full setup. GoldenSoft-Setup.exe runs this as administrator:
   1. installs Odoo 20 (the bundled official installer) if it is not on this PC
   2. copies the Golden Soft modules into Odoo
   3. creates the restaurant database (Arabic, Yemen, restaurant name, admin password)
      or, if it already exists, updates the Golden Soft modules in it
   4. makes this PC the restaurant server (network, firewall, service, daily backup)
   5. writes the sign-in details to C:\GoldenSoft\معلومات الدخول.txt
 Log: C:\GoldenSoft\logs
#>
param(
    [string]$ParamsFile = "",      # line 1: restaurant name, line 2: admin password (deleted after reading)
    [string]$Database = "restaurant",
    [string]$OdooInstaller = "",
    [switch]$NoServiceStart,
    [string]$AppDir = ""           # where GoldenSoft-Setup.exe put these files (the script may run from memory)
)
$ErrorActionPreference = "Stop"
$Here = if ($PSScriptRoot) { $PSScriptRoot } elseif ($AppDir) { $AppDir } else { Join-Path $env:ProgramFiles "GoldenSoft" }
$GS = "C:\GoldenSoft"
$Logs = "$GS\logs"
New-Item -ItemType Directory -Force -Path $GS, $Logs, "$GS\tmp" | Out-Null
# only administrators and Windows itself may read this folder (it holds the master password);
# the logs stay readable so they can be sent to support
& icacls $GS /inheritance:r /grant:r "*S-1-5-32-544:(OI)(CI)F" "*S-1-5-18:(OI)(CI)F" 2>&1 | Out-Null
& icacls $Logs /grant "*S-1-5-32-545:(OI)(CI)RX" 2>&1 | Out-Null
$stamp = Get-Date -Format yyyyMMdd-HHmmss
try { Start-Transcript -Path "$Logs\setup-$stamp.txt" -Force | Out-Null } catch { }
Remove-Item "$Logs\result.txt", "$Logs\error.txt" -ErrorAction SilentlyContinue

# PowerShell scripts are run from their text, not as script files, so a script execution
# policy set on the PC (group policy, security tools) does not stop the setup
function Ps1-Block([string]$Path) { [scriptblock]::Create([IO.File]::ReadAllText($Path)) }
function Ps1-TaskArgs([string]$Path, [string]$ArgText) {
    $cmd = "& ([scriptblock]::Create([IO.File]::ReadAllText('$($Path.Replace("'", "''"))'))) $ArgText"
    "-NoProfile -ExecutionPolicy Bypass -EncodedCommand " + [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($cmd))
}

function Step($t) { Write-Host ""; Write-Host "==== $t" }
function Find-Odoo {
    (Get-ChildItem "C:\Program Files" -Directory -ErrorAction SilentlyContinue |
        Where-Object Name -like "Odoo 20*" | Sort-Object Name | Select-Object -Last 1).FullName
}
function Odoo-Service { Get-Service -ErrorAction SilentlyContinue | Where-Object { $_.Name -like "odoo-server-20*" } | Select-Object -First 1 }

function Run-AsSystem([string]$Script, [string]$Arguments, [int]$TimeoutMin) {
    # Odoo's Windows service runs as SYSTEM: creating the database as SYSTEM too keeps its files
    # (attachments, images) in the folder the service reads
    $name = "Golden Soft setup"
    $done = "$GS\tmp\task-exit.txt"
    Remove-Item $done -ErrorAction SilentlyContinue
    $a = New-ScheduledTaskAction -Execute "powershell.exe" -Argument (Ps1-TaskArgs $Script "$Arguments -Done '$done'")
    $p = New-ScheduledTaskPrincipal -UserId "SYSTEM" -LogonType ServiceAccount -RunLevel Highest
    $s = New-ScheduledTaskSettingsSet -ExecutionTimeLimit (New-TimeSpan -Hours 3) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
    Register-ScheduledTask -TaskName $name -Action $a -Principal $p -Settings $s -Force | Out-Null
    Start-ScheduledTask -TaskName $name
    $t0 = Get-Date
    while (-not (Test-Path $done)) {
        Start-Sleep 5
        $mins = ((Get-Date) - $t0).TotalMinutes
        if ($mins -gt $TimeoutMin) { break }
        if ($mins -gt 1 -and (Get-ScheduledTask -TaskName $name).State -ne "Running" -and -not (Test-Path $done)) { break }
    }
    Unregister-ScheduledTask -TaskName $name -Confirm:$false -ErrorAction SilentlyContinue
    if (Test-Path $done) { return [int](Get-Content $done | Select-Object -First 1) }
    return 99
}

$ok = $false
try {
    # ------------------------------------------------------------ input
    $company = ""; $password = ""
    if ($ParamsFile -and (Test-Path $ParamsFile)) {
        $lines = @(Get-Content $ParamsFile -Encoding UTF8)
        if ($lines.Count -ge 1) { $company = "$($lines[0])".Trim() }
        if ($lines.Count -ge 2) { $password = "$($lines[1])" }
        Remove-Item $ParamsFile -Force
    }

    # ------------------------------------------------------------ 1. Odoo 20
    Step "1/5 Odoo 20"
    $root = Find-Odoo
    if (-not $root) {
        if (-not $OdooInstaller -or -not (Test-Path $OdooInstaller)) { throw "Odoo 20 installer not found." }
        Write-Host "Installing Odoo 20 (this takes several minutes) ..."
        $p = Start-Process $OdooInstaller -ArgumentList "/S" -Wait -PassThru
        Write-Host "Odoo installer exit: $($p.ExitCode)"
        $root = Find-Odoo
        if (-not $root) { throw "Odoo 20 was not installed (installer exit $($p.ExitCode))." }
    } else { Write-Host "Already installed." }
    Write-Host "Odoo: $root"
    $conf = Join-Path $root "server\odoo.conf"
    Get-Service -ErrorAction SilentlyContinue | Where-Object { $_.Name -like "postgresql*" -and $_.Status -ne "Running" } |
        ForEach-Object { try { Start-Service $_.Name; Write-Host "Started $($_.Name)" } catch { Write-Host "[!] $($_.Exception.Message)" } }

    # ------------------------------------------------------------ 2. modules
    Step "2/5 Golden Soft modules"
    $svc = Odoo-Service
    if ($svc -and $svc.Status -ne "Stopped") { Stop-Service $svc.Name -Force; Start-Sleep 3 }
    $addons = Join-Path $root "server\odoo\addons"
    $modules = Get-ChildItem (Join-Path $Here "addons") -Directory -Filter "gs_*"
    foreach ($m in $modules) {
        $dest = Join-Path $addons $m.Name
        if (Test-Path $dest) { Remove-Item $dest -Recurse -Force }
        Copy-Item $m.FullName $dest -Recurse -Force
        Write-Host "  $($m.Name)"
    }

    # Argon2id for passwords (argon2-cffi): the wheels that match the Python of this Odoo
    $py = Join-Path $root "python\python.exe"
    try {
        $ver = (& $py -c "import sys; print(f'{sys.version_info[0]}{sys.version_info[1]}')").Trim()
        $site = (& $py -c "import sys; print([p for p in sys.path if p.endswith('site-packages')][0])").Trim()
        $wheels = Join-Path $Here "wheels\cp$ver"
        & $py -c "import cffi" 2>$null
        $hasCffi = ($LASTEXITCODE -eq 0)
        if ((Test-Path $wheels) -and $site) {
            foreach ($w in Get-ChildItem $wheels -Filter "*.whl") {
                if ($hasCffi -and $w.Name -match "^(cffi|pycparser)-") { continue }   # keep Odoo's own
                & $py -m zipfile -e $w.FullName $site   # a wheel is a zip; Python unpacks it in place
            }
        }
        $argon = (& $py -c "from passlib.hash import argon2; print(argon2.has_backend())" 2>&1 | Select-Object -Last 1)
        Write-Host "Argon2 for passwords (Python $ver): $argon"
    } catch { Write-Host "[!] Argon2 not installed, passwords stay on PBKDF2: $($_.Exception.Message)" }

    # ------------------------------------------------------------ 3. database
    Step "3/5 Database '$Database'"
    $params = "$GS\tmp\params.json"
    $json = @{ company = $company; password = $password; modules = @($modules | ForEach-Object Name) } | ConvertTo-Json -Compress
    [IO.File]::WriteAllText($params, $json, [Text.UTF8Encoding]::new($false))
    $task = Join-Path $Here "gs-odoo-task.ps1"
    $tlog = "$Logs\database-$stamp.txt"
    $code = Run-AsSystem $task "-Root '$root' -Database $Database -ParamsFile '$params' -Log '$tlog'" 150
    Remove-Item $params -Force -ErrorAction SilentlyContinue
    if (Test-Path $tlog) { Get-Content $tlog -Encoding UTF8 | Select-Object -Last 40 | ForEach-Object { Write-Host "  | $_" } }
    if ($code -ne 0) { throw "Database step failed (code $code). See $tlog" }

    # ------------------------------------------------------------ 4. server
    Step "4/5 Server: network, firewall, service, daily backup"
    $setup = Join-Path $Here "server\setup-server.ps1"
    & (Ps1-Block $setup) -Database $Database -NoServiceRestart -ScriptDir (Split-Path $setup)
    $svc = Odoo-Service
    $up = $false
    if ($svc -and -not $NoServiceStart) {
        Start-Service $svc.Name
        for ($i = 0; $i -lt 60; $i++) {
            try { $r = Invoke-WebRequest "http://localhost:8069/web/login" -UseBasicParsing -TimeoutSec 15; if ($r.StatusCode -eq 200) { $up = $true; break } } catch { Start-Sleep 5 }
        }
        Write-Host "Odoo answering on http://localhost:8069: $up"
    }

    # ------------------------------------------------------------ 5. sign-in details
    Step "5/5 Sign-in details"
    $master = ((Get-Content $conf | Where-Object { $_ -match "^\s*admin_passwd\s*=" } | Select-Object -First 1) -split "=", 2)[1].Trim()
    $backupDir = if (Test-Path "D:\") { "D:\GoldenSoft-Backups" } else { "C:\GoldenSoft-Backups" }
    $ips = @(Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -notlike "127.*" -and $_.IPAddress -notlike "169.254.*" } | Select-Object -ExpandProperty IPAddress)
    $t = New-Object System.Text.StringBuilder
    [void]$t.AppendLine("Golden Soft — معلومات الدخول")
    [void]$t.AppendLine("تاريخ التثبيت: $(Get-Date -Format 'yyyy-MM-dd HH:mm')")
    [void]$t.AppendLine("")
    if ($company) { [void]$t.AppendLine("اسم المطعم: $company") }
    [void]$t.AppendLine("فتح النظام على هذا الحاسوب:   http://localhost:8069")
    foreach ($ip in $ips) { [void]$t.AppendLine("من الكاشيرات والأجهزة الأخرى:  http://$($ip):8069") }
    [void]$t.AppendLine("")
    [void]$t.AppendLine("اسم دخول المدير: admin")
    [void]$t.AppendLine("كلمة سر المدير: التي كتبتها أثناء التثبيت")
    [void]$t.AppendLine("")
    [void]$t.AppendLine("كلمة السر الرئيسية (لإدارة قواعد البيانات واستعادة النسخ الاحتياطية):")
    [void]$t.AppendLine("    $master")
    [void]$t.AppendLine("احفظها في مكان آمن.")
    [void]$t.AppendLine("")
    [void]$t.AppendLine("الأرقام السرية للموظفين في الكاشير: المدير 1111، الكاشير 2222، النادل 3333 (غيّرها من الموظفين).")
    [void]$t.AppendLine("النسخ الاحتياطي: كل يوم الساعة 23:30 في $backupDir")
    [void]$t.AppendLine("الترخيص: الإعدادات ← ترخيص Golden Soft (مهلة التفعيل 14 يوماً).")
    [void]$t.AppendLine("ثبّت عنوان IP لهذا الحاسوب في الراوتر حتى تجده الكاشيرات دائماً.")
    [IO.File]::WriteAllText("$GS\معلومات الدخول.txt", $t.ToString(), [Text.UTF8Encoding]::new($true))
    $ok = $true
} catch {
    Write-Host ""
    Write-Host "[!] FAILED: $($_.Exception.Message)"
    Write-Host $_.ScriptStackTrace
    try { "$($_.Exception.Message)" | Out-File "$Logs\error.txt" -Encoding UTF8 } catch { }
} finally {
    Remove-Item "$GS\tmp\*" -Force -ErrorAction SilentlyContinue
    Set-Content "$Logs\result.txt" $(if ($ok) { "OK" } else { "FAIL" })
    Stop-Transcript | Out-Null
}
if ($ok) { exit 0 } else { exit 1 }
