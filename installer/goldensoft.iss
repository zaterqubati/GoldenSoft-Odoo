; Golden Soft - Windows installer (Inno Setup 6)
; Built by .github/workflows/windows-installer.yml; payload\ and odoo_20.exe are staged by the workflow.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{6F3B2A71-9C4D-4E2B-A8F1-3D5C7E9B1A20}
AppName=Golden Soft
AppVerName=Golden Soft {#AppVersion}
AppVersion={#AppVersion}
AppPublisher=Golden Soft
DefaultDirName={autopf}\GoldenSoft
DisableDirPage=yes
DisableProgramGroupPage=yes
DefaultGroupName=Golden Soft
PrivilegesRequired=admin
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=Output
OutputBaseFilename=GoldenSoft-Setup
SetupIconFile=goldensoft.ico
UninstallDisplayIcon={app}\goldensoft.ico
UninstallDisplayName=Golden Soft
WizardStyle=modern
WizardImageFile=wizard-large.bmp,wizard-large-2x.bmp
WizardSmallImageFile=wizard-small.bmp,wizard-small-2x.bmp
Compression=lzma2/max
SolidCompression=yes
CloseApplications=no
RestartIfNeededByRun=no

[Languages]
#ifexist "Arabic.isl"
Name: "ar"; MessagesFile: "Arabic.isl"
#else
Name: "en"; MessagesFile: "compiler:Default.isl"
#endif

[Files]
Source: "payload\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
Source: "goldensoft.ico"; DestDir: "{app}"; Flags: ignoreversion
Source: "odoo_20.exe"; DestDir: "{tmp}"; Flags: deleteafterinstall nocompression; Check: not OdooInstalled

[Icons]
Name: "{commondesktop}\Golden Soft"; Filename: "http://localhost:8069"; IconFilename: "{app}\goldensoft.ico"
Name: "{group}\Golden Soft"; Filename: "http://localhost:8069"; IconFilename: "{app}\goldensoft.ico"
Name: "{group}\طريقة التثبيت والاستخدام"; Filename: "{app}\docs\طريقة التثبيت.html"
Name: "{group}\سجل التثبيت"; Filename: "C:\GoldenSoft\logs"

[Run]
Filename: "notepad.exe"; Parameters: """C:\GoldenSoft\معلومات الدخول.txt"""; Description: "عرض معلومات الدخول وكلمة السر الرئيسية (احفظها)"; Flags: postinstall runascurrentuser nowait skipifsilent; Check: SetupSucceeded
Filename: "http://localhost:8069"; Description: "فتح Golden Soft"; Flags: postinstall shellexec nowait skipifsilent; Check: SetupSucceeded

[Code]
var
  InfoPage: TInputQueryWizardPage;
  Updating, Failed: Boolean;

function OdooInstalled: Boolean;
var
  F: TFindRec;
begin
  Result := FindFirst(ExpandConstant('{commonpf64}\Odoo 20*'), F);
  if Result then FindClose(F);
end;

function SetupSucceeded: Boolean;
begin
  Result := not Failed;
end;

procedure InitializeWizard;
begin
  Updating := FileExists(ExpandConstant('{commonpf64}\GoldenSoft\gs-setup.ps1'));
  InfoPage := CreateInputQueryPage(wpWelcome,
    'بيانات المطعم',
    'اسم المطعم وكلمة سر المدير',
    'اكتب اسم المطعم كما سيظهر على الفواتير. مفتاح الترخيص يُربط بهذا الاسم.' + #13#10 +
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
    Result := 'تحديث Golden Soft على هذا الحاسوب.' + NewLine + 'البيانات الموجودة تبقى كما هي.'
  else
    Result := 'المطعم: ' + Trim(InfoPage.Values[0]) + NewLine +
      'سيتم تثبيت Odoo 20 وقاعدة البيانات ونظام المطعم، وتجهيز هذا الحاسوب كسيرفر للكاشيرات.' + NewLine +
      'المدة: من 10 إلى 25 دقيقة. لا تطفئ الحاسوب أثناء التثبيت.';
end;

procedure CurStepChanged(CurStep: TSetupStep);
var
  Code: Integer;
  Params, ParamsFile: String;
  Lines: TArrayOfString;
begin
  if CurStep <> ssPostInstall then Exit;
  ParamsFile := ExpandConstant('{tmp}\gs-params.txt');
  SetArrayLength(Lines, 2);
  if Updating then
  begin
    Lines[0] := ''; Lines[1] := '';
  end else begin
    Lines[0] := Trim(InfoPage.Values[0]); Lines[1] := InfoPage.Values[1];
  end;
  SaveStringsToUTF8File(ParamsFile, Lines, False);
  Params := '-NoProfile -ExecutionPolicy Bypass -File "' + ExpandConstant('{app}\gs-setup.ps1') + '"' +
    ' -ParamsFile "' + ParamsFile + '" -OdooInstaller "' + ExpandConstant('{tmp}\odoo_20.exe') + '"';
  if ExpandConstant('{param:NOSERVICE|0}') = '1' then Params := Params + ' -NoServiceStart';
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
    MsgBox('لم يكتمل التثبيت (الرمز ' + IntToStr(Code) + ').' + #13#10 +
      'السجل في المجلد C:\GoldenSoft\logs، أرسله للدعم الفني.' + #13#10 +
      'يمكنك تشغيل ملف التثبيت مرة أخرى بعد حل المشكلة، ولن تُفقد أي بيانات.', mbError, MB_OK);
  end;
end;
