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
    [string]$OdooSha256 = "",      # of the bundled installer: a damaged copy is not run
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
function Odoo-Folders {
    @(Get-ChildItem "C:\Program Files" -Directory -ErrorAction SilentlyContinue |
        Where-Object Name -like "Odoo 20*" | Sort-Object Name -Descending | ForEach-Object { $_.FullName })
}
function Odoo-Missing([string]$Dir) {
    # what a finished Odoo 20 install has; a folder left by an interrupted install lacks some of it
    @("python\python.exe", "server\odoo-bin", "server\odoo.conf") | Where-Object { -not (Test-Path (Join-Path $Dir $_)) }
}
function Find-Odoo {
    foreach ($d in Odoo-Folders) { if (-not (Odoo-Missing $d)) { return $d } }
    return $null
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

function Get-OdooInstaller {
    # the bundled installer; when it is missing or damaged on this PC, Odoo's official site
    if ($OdooInstaller -and (Test-Path -LiteralPath $OdooInstaller)) {
        try {
            $fs = [IO.File]::OpenRead($OdooInstaller)
            try { $h = [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($fs)).Replace("-", "") } finally { $fs.Dispose() }
            if (-not $OdooSha256 -or $h -eq $OdooSha256) { Write-Host "Odoo installer: $OdooInstaller"; return $OdooInstaller }
            Write-Host "[!] The bundled Odoo installer is damaged (SHA256 $h)."
        } catch { Write-Host "[!] The bundled Odoo installer cannot be read: $($_.Exception.Message)" }
    } else { Write-Host "[!] The bundled Odoo installer is gone: $OdooInstaller" }
    try {
        Get-MpThreatDetection -ErrorAction Stop | Where-Object { "$($_.Resources)" -match "odoo|GoldenSoft" } | Select-Object -Last 3 |
            ForEach-Object { Write-Host "    Windows Defender: $($_.InitialDetectionTime) $($_.Resources -join ' ')" }
    } catch { }
    $url = "https://nightly.odoo.com/20.0/nightly/windows/odoo_20.0.latest.exe"
    $web = "$GS\setup\odoo-web.exe"
    New-Item -ItemType Directory -Force -Path "$GS\setup" | Out-Null
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    $ProgressPreference = "SilentlyContinue"
    for ($i = 1; $i -le 3; $i++) {
        try {
            Write-Host "Downloading Odoo 20 from its official site (try $i) ..."
            Invoke-WebRequest $url -OutFile $web -UseBasicParsing
            $mb = [math]::Round((Get-Item -LiteralPath $web).Length / 1MB)
            Write-Host "Downloaded: $mb MB"
            if ($mb -ge 200) { return $web }
        } catch { Write-Host "  $($_.Exception.Message)" }
        Start-Sleep 5
    }
    throw "ملف تثبيت Odoo 20 حُذف من هذا الجهاز أثناء التثبيت (غالباً من برنامج الحماية)، وتعذّر تنزيله من الإنترنت. أضف المجلد C:\GoldenSoft إلى استثناءات برنامج الحماية، أو صِل الجهاز بالإنترنت، ثم أعد التثبيت."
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
        foreach ($d in Odoo-Folders) {
            Write-Host "Incomplete Odoo folder (an earlier install did not finish): $d - missing: $((Odoo-Missing $d) -join ', '). Installing Odoo again."
        }
        # not Get-PSDrive: under a strict script policy (AllSigned) it waits forever for an answer nobody sees
        $freeGB = [math]::Round(([IO.DriveInfo]::new("C")).AvailableFreeSpace / 1GB, 1)
        Write-Host "Free space on C: $freeGB GB"
        if ($freeGB -lt 4) { throw "المساحة الفارغة في القرص C هي $freeGB جيجا فقط، والنظام يحتاج 4 جيجا على الأقل. وفّر مساحة ثم أعد التثبيت." }
        Write-Host "Installing Odoo 20 (this takes several minutes) ..."
        $p = Start-Process (Get-OdooInstaller) -ArgumentList "/S" -Wait -PassThru
        Write-Host "Odoo installer exit: $($p.ExitCode)"
        $root = Find-Odoo
        if (-not $root) {
            $d = Odoo-Folders | Select-Object -First 1
            $miss = if ($d) { (Odoo-Missing $d) -join ", " } else { "the whole Odoo folder" }
            throw "لم يكتمل تثبيت Odoo (رمز $($p.ExitCode))، الناقص: $miss. غالباً برنامج الحماية حذف ملفات أو منع التثبيت: أوقفه أو أضف C:\Program Files إلى الاستثناءات، ثم أعد التثبيت."
        }
    } else { Write-Host "Already installed." }
    Write-Host "Odoo: $root"
    $conf = Join-Path $root "server\odoo.conf"
    Get-Service -ErrorAction SilentlyContinue | Where-Object { $_.Name -like "postgresql*" -and $_.Status -ne "Running" -and $_.StartType -ne "Disabled" } |
        ForEach-Object { try { Start-Service $_.Name; Write-Host "Started $($_.Name)" } catch { Write-Host "(not started: $($_.Name): $($_.Exception.Message))" } }

    # ------------------------------------------------------------ database server
    # Odoo's own installer leaves out PostgreSQL when it finds one on the PC, even an old or
    # broken one (seen: an old "PostgreSQL_For_Odoo" 9.5 service that cannot start). When the
    # server odoo.conf points to does not answer, Golden Soft runs its own on port 5433.
    Step "1b/5 Database server"
    $py = Join-Path $root "python\python.exe"
    function Conf-Get([string]$k) {
        $l = Get-Content $conf | Where-Object { $_ -match "^\s*$k\s*=" } | Select-Object -First 1
        if ($l) { $v = ($l -split "=", 2)[1].Trim(); if ($v -and $v -ne "False") { return $v } }
        return $null
    }
    function Conf-Set([string]$k, [string]$v) {
        $lines = @(Get-Content $conf)
        if ($lines | Where-Object { $_ -match "^\s*$k\s*=" }) { $lines = $lines | ForEach-Object { if ($_ -match "^\s*$k\s*=") { "$k = $v" } else { $_ } } }
        else { $lines = $lines + "$k = $v" }
        Set-Content $conf $lines -Encoding ASCII
    }
    function Run-Native([scriptblock]$b) {
        $ErrorActionPreference = "Continue"
        & $b 2>&1 | ForEach-Object { Write-Host "  $_" }
        return $LASTEXITCODE
    }
    function Pg-Answers([string]$port, [int]$tries = 1) {
        $u = if (Conf-Get "db_user") { Conf-Get "db_user" } else { "openpg" }
        $w = if (Conf-Get "db_password") { Conf-Get "db_password" } else { "openpgpwd" }
        $code = "import sys, psycopg2; psycopg2.connect(dbname='postgres', host='localhost', port=sys.argv[1], user=sys.argv[2], password=sys.argv[3], connect_timeout=5); print('PGOK')"
        for ($i = 0; $i -lt $tries; $i++) {
            $ErrorActionPreference = "Continue"
            $out = & $py -c $code $port $u $w 2>&1 | ForEach-Object { "$_" }
            $ErrorActionPreference = "Stop"
            if ($out -match "PGOK") { return $true }
            if ($i -eq $tries - 1) { Write-Host "  port $($port): $(($out | Select-Object -Last 1))" }
            Start-Sleep 3
        }
        return $false
    }
    $pgPort = if (Conf-Get "db_port") { Conf-Get "db_port" } else { "5432" }
    $own = Join-Path $Here "pgsql\bin"
    $ownSvc = "GoldenSoft-PostgreSQL"
    if ($pgPort -eq "5433" -and (Get-Service $ownSvc -ErrorAction SilentlyContinue)) {
        try { Start-Service $ownSvc } catch { }
    }
    if (Pg-Answers $pgPort 4) {
        Write-Host "Database server on port $pgPort answers."
    } else {
        if (-not (Test-Path "$own\pg_ctl.exe")) { throw "لا يوجد خادم قاعدة بيانات يعمل لـ Odoo على هذا الجهاز." }
        Write-Host "No working database server on port $pgPort. Setting up Golden Soft's own on port 5433."
        $data = "$GS\pgdata"
        $pgPass = $null
        if (-not (Test-Path "$data\PG_VERSION")) {
            New-Item -ItemType Directory -Force -Path $data | Out-Null
            # initdb drops administrator rights, so this user and the service account get the folder
            $me = [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
            & icacls $data /grant "*$($me):(OI)(CI)F" "*S-1-5-20:(OI)(CI)F" /T /Q 2>&1 | Out-Null
            $pwf = Join-Path $env:TEMP "gs-pgpw-$stamp.txt"
            # a password of its own for each new install (older installs keep theirs)
            $pgPass = -join ((48..57) + (65..90) + (97..122) | Get-Random -Count 24 | ForEach-Object { [char]$_ })
            [IO.File]::WriteAllText($pwf, $pgPass)
            $rc = Run-Native { & "$own\initdb.exe" -D $data -U openpg "--pwfile=$pwf" -E UTF8 --locale=C -A scram-sha-256 }
            Remove-Item $pwf -Force -ErrorAction SilentlyContinue
            if (-not (Test-Path "$data\PG_VERSION")) { throw "تعذّر تجهيز قاعدة البيانات (initdb $rc)." }
            Add-Content "$data\postgresql.conf" "`nport = 5433`nlisten_addresses = 'localhost'`n"
        }
        # the service runs as NetworkService, which must own its data folder
        & icacls $data /grant "*S-1-5-20:(OI)(CI)F" /T /Q 2>&1 | Out-Null
        if (-not (Get-Service $ownSvc -ErrorAction SilentlyContinue)) {
            $rc = Run-Native { & "$own\pg_ctl.exe" register -N $ownSvc -U "NT AUTHORITY\NetworkService" -D $data -S auto -w }
            Write-Host "  pg_ctl register: $rc"
        }
        Start-Service $ownSvc
        if (-not $pgPass) {
            # existing data folder: the password it was made with (Golden Soft's own, or the first installs' one)
            $pgPass = if ((Conf-Get "db_port") -eq "5433" -and (Conf-Get "db_password")) { Conf-Get "db_password" } else { "openpgpwd" }
        }
        Conf-Set "db_host" "localhost"; Conf-Set "db_port" "5433"; Conf-Set "db_user" "openpg"; Conf-Set "db_password" $pgPass
        if (-not (Pg-Answers "5433" 10)) { throw "خادم قاعدة البيانات الخاص بـ GOLDEN ERP لا يستجيب. السجل في $data\log" }
        Write-Host "Golden Soft database server answers on port 5433."
    }

    # ------------------------------------------------------------ 2. modules
    Step "2/5 GOLDEN ERP modules"
    $svc = Odoo-Service
    if ($svc -and $svc.Status -ne "Stopped") { Stop-Service $svc.Name -Force; Start-Sleep 3 }

    # lighter: no log line for every page and picture the browser asks for, one background job
    # thread instead of two (the restaurant needs no more), and for GOLDEN ERP's own database
    # server settings that suit Odoo (more memory for cache, no JIT, which slows Odoo's queries).
    Conf-Set "log_handler" ":INFO,werkzeug:WARNING"
    Conf-Set "max_cron_threads" "1"
    $ownData = "$GS\pgdata"
    if ((Conf-Get "db_port") -eq "5433" -and (Test-Path "$ownData\PG_VERSION") -and (Get-Service $ownSvc -ErrorAction SilentlyContinue)) {
        try {
            $ramMb = [int]((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1MB)
            $shared = [Math]::Max(128, [Math]::Min(1024, [int]($ramMb / 8)))
            $cache = [Math]::Max(512, [int]($ramMb / 2))
            $tuning = "# GOLDEN ERP: written by the installer, read from postgresql.conf`r`n" +
                "shared_buffers = $($shared)MB`r`neffective_cache_size = $($cache)MB`r`n" +
                "work_mem = 16MB`r`nmaintenance_work_mem = 128MB`r`nrandom_page_cost = 1.1`r`n" +
                "jit = off`r`nmax_connections = 100`r`n"
            $tfile = "$ownData\gs_tuning.conf"
            $old = if (Test-Path $tfile) { [IO.File]::ReadAllText($tfile) } else { "" }
            if ($old -ne $tuning) {
                [IO.File]::WriteAllText($tfile, $tuning)
                if (-not (Select-String -Path "$ownData\postgresql.conf" -Pattern "gs_tuning.conf" -Quiet)) {
                    Add-Content "$ownData\postgresql.conf" "`ninclude_if_exists = 'gs_tuning.conf'`n"
                }
                Restart-Service $ownSvc -Force
                if (-not (Pg-Answers "5433" 10)) {
                    # never leave the database down for a speed setting: take it out again
                    Remove-Item $tfile -Force
                    Restart-Service $ownSvc -Force
                    Write-Host "[!] database settings left as they were"
                } else { Write-Host "Database server settings: shared_buffers $($shared)MB, cache $($cache)MB, jit off" }
            }
        } catch { Write-Host "[!] database settings not changed: $($_.Exception.Message)" }
    }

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
    if ($code -ne 0) {
        $why = if (Test-Path $tlog) { Get-Content $tlog -Encoding UTF8 | Where-Object { $_ -match "\[!\]" } | Select-Object -Last 1 } else { "" }
        throw "Database step failed (code $code): $($why -replace '^\s*\[!\]\s*', ''). See $tlog"
    }

    # ------------------------------------------------------------ 4. server
    Step "4/5 Server: network, firewall, service, daily backup"
    $setup = Join-Path $Here "server\setup-server.ps1"
    & (Ps1-Block $setup) -Database $Database -NoServiceRestart -ScriptDir (Split-Path $setup)
    $svc = Odoo-Service
    $up = $false
    if ($svc -and -not $NoServiceStart) {
        # a start that fails at first is tried again by the service itself, so wait for the page
        try { Start-Service $svc.Name } catch { Write-Host "  $($_.Exception.Message)" }
        for ($i = 0; $i -lt 60; $i++) {
            try { $r = Invoke-WebRequest "http://localhost:8069/web/login" -UseBasicParsing -TimeoutSec 15; if ($r.StatusCode -eq 200) { $up = $true; break } } catch { Start-Sleep 5 }
        }
        Write-Host "Odoo answering on http://localhost:8069: $up"
        if (-not $up) {
            # its own words, from a short run by hand
            $e = "$GS\tmp\odoo-start.txt"
            $q = Start-Process $py -ArgumentList "`"$root\server\odoo-bin`" -c `"$conf`"" -WorkingDirectory "$root\python" -WindowStyle Hidden -PassThru -RedirectStandardError $e
            if (-not $q.WaitForExit(20000)) { Stop-Process -Id $q.Id -Force -ErrorAction SilentlyContinue }
            $why = Get-Content $e -Tail 15 -ErrorAction SilentlyContinue
            $why | ForEach-Object { Write-Host "  | $_" }
            throw "تم تثبيت النظام لكنه لم يفتح على هذا الجهاز. $(@($why | Where-Object { $_ })[-1])"
        }
    }

    # ------------------------------------------------------------ 5. sign-in details
    Step "5/5 Sign-in details"
    $master = ((Get-Content $conf | Where-Object { $_ -match "^\s*admin_passwd\s*=" } | Select-Object -First 1) -split "=", 2)[1].Trim()
    $backupDir = if (Test-Path "D:\") { "D:\GoldenSoft-Backups" } else { "C:\GoldenSoft-Backups" }
    $ips = @(Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -notlike "127.*" -and $_.IPAddress -notlike "169.254.*" } | Select-Object -ExpandProperty IPAddress)
    $t = New-Object System.Text.StringBuilder
    [void]$t.AppendLine("GOLDEN ERP — معلومات الدخول")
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
    [void]$t.AppendLine("الترخيص: لا يعمل النظام قبل التفعيل. افتح النظام، انسخ «رمز الطلب» الظاهر وأرسله لنا، ثم الصق المفتاح واضغط «تفعيل المفتاح».")
    [void]$t.AppendLine("ثبّت عنوان IP لهذا الحاسوب في الراوتر حتى تجده الكاشيرات دائماً.")
    [IO.File]::WriteAllText("$GS\معلومات الدخول.txt", $t.ToString(), [Text.UTF8Encoding]::new($true))
    # passwords inside: the account that installed, administrators and the system only (not every user of this PC)
    $meSid = [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
    & icacls "$GS\معلومات الدخول.txt" /inheritance:r /grant:r "*$($meSid):(F)" "*S-1-5-32-544:(F)" "*S-1-5-18:(F)" /Q 2>&1 | Out-Null
    $ok = $true
} catch {
    Write-Host ""
    Write-Host "[!] FAILED: $($_.Exception.Message)"
    Write-Host $_.ScriptStackTrace
    try { "$($_.Exception.Message)" | Out-File "$Logs\error.txt" -Encoding UTF8 } catch { }
} finally {
    Remove-Item "$GS\tmp\*" -Force -ErrorAction SilentlyContinue
    Remove-Item "$GS\setup\odoo-web.exe" -Force -ErrorAction SilentlyContinue
    Set-Content "$Logs\result.txt" $(if ($ok) { "OK" } else { "FAIL" })
    Stop-Transcript | Out-Null
}
if ($ok) { exit 0 } else { exit 1 }
