; GOLDEN ERP - Windows installer (Inno Setup 6)
; Built by .github/workflows/windows-installer.yml; payload\ and odoo_20.exe are staged by the workflow.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif
#define OdooSHA256 GetSHA256OfFile("odoo_20.exe")

[Setup]
AppId={{6F3B2A71-9C4D-4E2B-A8F1-3D5C7E9B1A20}
AppName=GOLDEN ERP
AppVerName=GOLDEN ERP {#AppVersion}
AppVersion={#AppVersion}
AppPublisher=GOLDEN ERP
DefaultDirName={autopf}\GoldenSoft
DisableDirPage=yes
DisableProgramGroupPage=yes
DefaultGroupName=GOLDEN ERP
PrivilegesRequired=admin
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=Output
#ifdef UpdateOnly
; the update for a PC that already has GOLDEN ERP: the same files without Odoo's own installer
OutputBaseFilename=GoldenSoft-Update
#else
OutputBaseFilename=GoldenSoft-Setup
#endif
SetupIconFile=golden-erp.ico
UninstallDisplayIcon={app}\golden-erp.ico
UninstallDisplayName=GOLDEN ERP
WizardStyle=modern
WizardImageFile=wizard-large.bmp,wizard-large-2x.bmp
WizardSmallImageFile=wizard-small.bmp,wizard-small-2x.bmp
Compression=lzma2/max
SolidCompression=yes
CloseApplications=no
RestartIfNeededByRun=no
SetupLogging=yes

[Languages]
#ifexist "Arabic.isl"
Name: "ar"; MessagesFile: "Arabic.isl"
#else
Name: "en"; MessagesFile: "compiler:Default.isl"
#endif

[Files]
Source: "payload\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
Source: "golden-erp.ico"; DestDir: "{app}"; Flags: ignoreversion
; not in the user's Temp folder: programs that run from there are what security software removes first
#ifndef UpdateOnly
Source: "odoo_20.exe"; DestDir: "C:\GoldenSoft\setup"; Flags: deleteafterinstall ignoreversion nocompression; Check: not OdooInstalled
#endif

[InstallDelete]
; the shortcuts of the old name (Golden Soft), replaced by the GOLDEN ERP ones below
Type: files; Name: "{commondesktop}\Golden Soft.url"
Type: files; Name: "{commondesktop}\Golden Soft.lnk"
Type: files; Name: "{group}\Golden Soft.url"
Type: files; Name: "{group}\Golden Soft.lnk"

[Icons]
Name: "{commondesktop}\GOLDEN ERP"; Filename: "http://localhost:8069"; IconFilename: "{app}\golden-erp.ico"
Name: "{group}\GOLDEN ERP"; Filename: "http://localhost:8069"; IconFilename: "{app}\golden-erp.ico"
Name: "{group}\طريقة التثبيت والاستخدام"; Filename: "{app}\docs\طريقة التثبيت.html"
Name: "{group}\سجل التثبيت"; Filename: "C:\GoldenSoft\logs"

[Run]
; Windows keeps old shortcut pictures in a cache: ask it to read them again
Filename: "{sys}\ie4uinit.exe"; Parameters: "-show"; Flags: runhidden nowait skipifdoesntexist
Filename: "notepad.exe"; Parameters: """C:\GoldenSoft\معلومات الدخول.txt"""; Description: "عرض معلومات الدخول وكلمة السر الرئيسية (احفظها)"; Flags: postinstall runascurrentuser nowait skipifsilent; Check: SetupSucceeded
Filename: "http://localhost:8069"; Description: "فتح GOLDEN ERP"; Flags: postinstall shellexec nowait skipifsilent; Check: SetupSucceeded

[Code]
var
  InfoPage: TInputQueryWizardPage;
  Updating, Failed: Boolean;

function OdooInstalled: Boolean;
var
  F: TFindRec;
  D: String;
begin
  // a finished Odoo 20 install only: a folder left by an interrupted install does not count,
  // so Odoo's installer is shipped and run again
  Result := False;
  if FindFirst(ExpandConstant('{commonpf64}\Odoo 20*'), F) then
  begin
    try
      repeat
        D := ExpandConstant('{commonpf64}\') + F.Name;
        if FileExists(D + '\python\python.exe') and FileExists(D + '\server\odoo-bin') and
           FileExists(D + '\server\odoo.conf') then Result := True;
      until Result or not FindNext(F);
    finally
      FindClose(F);
    end;
  end;
end;

function GsInstalled: Boolean;
begin
  Result := FileExists(ExpandConstant('{commonpf64}\GoldenSoft\gs-setup.ps1')) and
    FileExists('C:\GoldenSoft\معلومات الدخول.txt') and OdooInstalled;
end;

#ifdef UpdateOnly
function InitializeSetup: Boolean;
begin
  Result := GsInstalled;
  if not Result then
    SuppressibleMsgBox('هذا ملف تحديث فقط، ولا يوجد GOLDEN ERP مثبَّت على هذا الجهاز.' + Chr(13) + Chr(10) +
      'للتثبيت الأول استخدم ملف GoldenSoft-Setup.exe.', mbError, MB_OK, IDOK);
end;
#endif

function SetupSucceeded: Boolean;
begin
  Result := not Failed;
end;

procedure InitializeWizard;
var
  NL: String;
begin
  // a variable, on purpose: #13#10 joined to an Arabic constant is turned into "?????" by the compiler
  NL := Chr(13) + Chr(10);
  // an update only after a setup that finished (it writes the sign-in details last);
  // after a failed attempt the wizard asks for the restaurant name and password again
  Updating := FileExists(ExpandConstant('{commonpf64}\GoldenSoft\gs-setup.ps1')) and
    FileExists('C:\GoldenSoft\معلومات الدخول.txt');
  InfoPage := CreateInputQueryPage(wpWelcome,
    'بيانات المطعم',
    'اسم المطعم وكلمة سر المدير',
    'اكتب اسم المطعم كما سيظهر على الفواتير. مفتاح الترخيص يُربط بهذا الاسم.' + NL +
    'اسم دخول المدير هو admin.');
  InfoPage.Add('اسم المطعم:', False);
  InfoPage.Add('كلمة سر المدير (6 أحرف على الأقل):', True);
  InfoPage.Add('أعد كتابة كلمة السر:', True);
  InfoPage.Values[0] := ExpandConstant('{param:COMPANY|}');
  InfoPage.Values[1] := ExpandConstant('{param:ADMINPASS|}');
  InfoPage.Values[2] := ExpandConstant('{param:ADMINPASS|}');
end;

function ShouldSkipPage(PageID: Integer): Boolean;
begin
  Result := (PageID = InfoPage.ID) and Updating;
end;

function NextButtonClick(CurPageID: Integer): Boolean;
begin
  Result := True;
  if (CurPageID = InfoPage.ID) and not Updating then
  begin
    if Trim(InfoPage.Values[0]) = '' then
    begin
      MsgBox('اكتب اسم المطعم.', mbError, MB_OK); Result := False;
    end
    else if Length(InfoPage.Values[1]) < 6 then
    begin
      MsgBox('كلمة السر قصيرة، اكتب 6 أحرف على الأقل.', mbError, MB_OK); Result := False;
    end
    else if InfoPage.Values[1] <> InfoPage.Values[2] then
    begin
      MsgBox('كلمتا السر غير متطابقتين.', mbError, MB_OK); Result := False;
    end;
  end;
end;

function ReadyMemoText: String;
begin
  Result := '';
end;

function UpdateReadyMemo(Space, NewLine, MemoUserInfoInfo, MemoDirInfo, MemoTypeInfo,
  MemoComponentsInfo, MemoGroupInfo, MemoTasksInfo: String): String;
begin
  if Updating then
    Result := 'تحديث GOLDEN ERP على هذا الحاسوب.' + NewLine + 'البيانات الموجودة تبقى كما هي.'
  else
    Result := 'المطعم: ' + Trim(InfoPage.Values[0]) + NewLine +
      'سيتم تثبيت Odoo 20 وقاعدة البيانات ونظام المطعم، وتجهيز هذا الحاسوب كسيرفر للكاشيرات.' + NewLine +
      'المدة: من 10 إلى 25 دقيقة. لا تطفئ الحاسوب أثناء التثبيت.';
end;

function Q(S: String): String;
begin
  // a PowerShell single-quoted string
  StringChangeEx(S, '''', '''''', True);
  Result := '''' + S + '''';
end;

function SetupError: String;
var
  Err: TArrayOfString;
  I: Integer;
begin
  Result := '';
  if LoadStringsFromFile('C:\GoldenSoft\logs\error.txt', Err) then
    for I := 0 to GetArrayLength(Err) - 1 do
      if (I < 8) and (Trim(Err[I]) <> '') then Result := Result + Trim(Err[I]) + #13#10;
end;

function OdooSetupFile: String;
begin
  // Odoo's installer; when something on the PC removed it after it was unpacked, unpack it again
  Result := 'C:\GoldenSoft\setup\odoo_20.exe';
  if OdooInstalled or FileExists(Result) then Exit;
#ifdef UpdateOnly
  Exit;
#endif
  Log('odoo_20.exe is gone from C:\GoldenSoft\setup, unpacking it again');
  try
    ExtractTemporaryFile('odoo_20.exe');
    Result := ExpandConstant('{tmp}\odoo_20.exe');
    Log('unpacked again: ' + Result);
  except
    Log('could not unpack it again: ' + GetExceptionMessage);
  end;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  Code: Integer;
begin
  // an update replaces GOLDEN ERP's own PostgreSQL files: its service holds them open, so it is
  // stopped here (the setup step after the copy starts it again). Odoo waits for it for a moment.
  // Another PostgreSQL on the PC is never touched.
  Result := '';
  Exec(ExpandConstant('{sys}\net.exe'), 'stop GoldenSoft-PostgreSQL /y', '', SW_HIDE, ewWaitUntilTerminated, Code);
end;

procedure CurStepChanged(CurStep: TSetupStep);
var
  Code: Integer;
  Params, ParamsFile, Reason, NL: String;
  Lines: TArrayOfString;
begin
  if CurStep <> ssPostInstall then Exit;
  NL := Chr(13) + Chr(10);
  ParamsFile := ExpandConstant('{tmp}\gs-params.txt');
  SetArrayLength(Lines, 2);
  if Updating then
  begin
    Lines[0] := ''; Lines[1] := '';
  end else begin
    Lines[0] := Trim(InfoPage.Values[0]); Lines[1] := InfoPage.Values[1];
  end;
  SaveStringsToUTF8File(ParamsFile, Lines, False);
  // the script is run from its text, not with -File: a script execution policy set on the PC
  // (group policy, security tools) cannot stop it, and any error is written to logs\error.txt
  Params := ' -ParamsFile ' + Q(ParamsFile) + ' -OdooInstaller ' + Q(OdooSetupFile) + ' -OdooSha256 ' + Q('{#OdooSHA256}') +
    ' -AppDir ' + Q(ExpandConstant('{app}'));
  if ExpandConstant('{param:NOSERVICE|0}') = '1' then Params := Params + ' -NoServiceStart';
  // NonInteractive: a question nobody can see becomes an error with its text, not an endless wait
  Params := '-NoProfile -NonInteractive -ExecutionPolicy Bypass -Command "& { try { & ([scriptblock]::Create([IO.File]::ReadAllText(' +
    Q(ExpandConstant('{app}\gs-setup.ps1')) + ')))' + Params + ' } catch { $d = ''C:\GoldenSoft\logs''; ' +
    'New-Item -ItemType Directory -Force -Path $d | Out-Null; ($_ | Out-String) | Out-File (Join-Path $d ''error.txt'') -Encoding UTF8; exit 3 } }"';
  ForceDirectories('C:\GoldenSoft\logs');
  DeleteFile('C:\GoldenSoft\logs\error.txt');
  Log('powershell.exe ' + Params);
  WizardForm.StatusLabel.Caption := 'جارٍ تجهيز Odoo وقاعدة البيانات ونظام المطعم... قد يستغرق من 10 إلى 25 دقيقة، لا تغلق هذه النافذة.';
  WizardForm.FilenameLabel.Caption := '';
  WizardForm.ProgressGauge.Style := npbstMarquee;
  try
    if not Exec('powershell.exe', Params, '', SW_HIDE, ewWaitUntilTerminated, Code) then Code := -1;
  finally
    WizardForm.ProgressGauge.Style := npbstNormal;
  end;
  DeleteFile(ParamsFile);
  if Code <> 0 then
  begin
    Failed := True;
    Reason := SetupError;
    Log('setup failed, code ' + IntToStr(Code) + ': ' + Reason);
    if Reason <> '' then Reason := NL + 'السبب: ' + Reason;
    SuppressibleMsgBox('لم يكتمل التثبيت (الرمز ' + IntToStr(Code) + ').' + Reason + NL +
      'صوّر هذه الرسالة وأرسلها للدعم الفني. السجل في المجلد C:\GoldenSoft\logs' + NL +
      'يمكنك تشغيل ملف التثبيت مرة أخرى بعد حل المشكلة، ولن تُفقد أي بيانات.', mbError, MB_OK, IDOK);
  end;
end;
