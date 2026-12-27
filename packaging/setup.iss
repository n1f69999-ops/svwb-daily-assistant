[Setup]
AppId=SVWB-Daily-{#Track}
AppName={#Title}
AppVersion={#Version}
#if Track == "stable"
VersionInfoVersion={#Version}.0
VersionInfoProductVersion={#Version}.0
#endif
AppVerName={#Title} {#Version}
DefaultDirName={localappdata}\Programs\SVWB-Daily-{#Track}
DisableProgramGroupPage=yes
#if Kind == "Setup"
DisableDirPage=no
AppendDefaultDirName=yes
DisableReadyPage=no
#else
DisableDirPage=yes
#endif
PrivilegesRequired=lowest
WizardStyle=modern
SetupIconFile=..\daily-app\ui-assets\fennie-1A.ico
UninstallDisplayIcon={app}\Daily.exe
OutputDir={#Destination}
OutputBaseFilename=SVWB-Daily-{#Kind}
Compression=lzma2/fast
SolidCompression=yes
ArchitecturesAllowed=x64compatible
MinVersion=10.0
AppMutex=SVWB-Daily-{#Track}
SetupMutex=SVWB-Daily-Installing-{#Track}
CloseApplications=no
RestartApplications=no
CreateUninstallRegKey=not IsProbe
UsePreviousAppDir=not IsProbe
ChangesAssociations=no
[Languages]
Name: "zh"; MessagesFile: "..\work\release-lab\ChineseSimplified.isl"
[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"
[Dirs]
Name: "{app}\work\maa-readonly-deps\maa\bin\plugins"
[Files]
#if Kind == "Setup"
Source: "{#Payload}\runtime\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs
#endif
Source: "{#Payload}\client\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs
[Icons]
#if Kind == "Setup"
Name: "{userprograms}\{#Title}"; Filename: "{app}\Daily.exe"; WorkingDir: "{app}"; Check: not IsProbe
Name: "{userdesktop}\{#Title}"; Filename: "{app}\Daily.exe"; WorkingDir: "{app}"; Tasks: desktopicon; Check: not IsProbe
#endif
[Run]
Filename: "{app}\Daily.exe"; Description: "打开{#Title}"; Flags: nowait postinstall skipifsilent; Check: not IsProbe
Filename: "{app}\Daily.exe"; Flags: nowait skipifnotsilent; Check: RelaunchAfterUpdate
[Code]
function IsProbe(): Boolean;
begin
  Result := ExpandConstant('{param:SVWBPROBE|0}') = '1';
end;

function RelaunchAfterUpdate(): Boolean;
begin
  Result := (not IsProbe) and (ExpandConstant('{param:SVWBUPDATE|0}') = '1')
    and (ExpandConstant('{param:SVWBAUTO|0}') = '1');
end;

function ShouldSkipPage(PageID: Integer): Boolean;
begin
#if Kind == "Update"
  Result := (PageID = wpSelectTasks);
#else
  { In-app full upgrades pass the existing directory. Manual setup stays editable. }
  Result := ((PageID = wpSelectDir) or (PageID = wpSelectTasks))
    and (ExpandConstant('{param:SVWBUPDATE|0}') = '1')
    and FileExists(AddBackslash(WizardDirValue) + 'Daily.exe');
#endif
end;

function CheckDestination(const Dir: String): String;
var
  Base: String;
  Identity: AnsiString;
begin
  Result := '';
  Base := AddBackslash(Dir);
  if FileExists(Base + 'Daily.exe') or FileExists(Base + 'edition.txt') then
  begin
    if not LoadStringFromFile(Base + 'edition.txt', Identity)
        or (Identity <> '{#Identity}') then
      Result := '此目录包含其他程序或不同版本通道的助手，请选择单独的文件夹。';
  end
  else if DirExists(Base + 'python') or DirExists(Base + 'daily-app')
       or DirExists(Base + 'work') or DirExists(Base + 'rabbit-app')
       or DirExists(Base + 'outputs') or FileExists(Base + 'release.json') then
    Result := '所选目录中有同名程序文件。请为助手新建单独的文件夹，避免覆盖已有内容。';
end;

function NextButtonClick(CurPageID: Integer): Boolean;
var
  Reason: String;
begin
  Result := True;
  if (CurPageID = wpSelectDir) and not WizardSilent then
  begin
    Reason := CheckDestination(WizardDirValue);
    Result := Reason = '';
    if not Result then MsgBox(Reason, mbError, MB_OK);
  end;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  Runtime: AnsiString;
begin
  Result := CheckDestination(ExpandConstant('{app}'));
  if Result <> '' then exit;
#if Kind == "Update"
  if not LoadStringFromFile(ExpandConstant('{app}\runtime.txt'), Runtime)
    or (Runtime <> '{#Runtime}') or not FileExists(ExpandConstant('{app}\python\pythonw.exe'))
    or not FileExists(ExpandConstant('{app}\Daily.exe')) then
    Result := '需要先安装对应通道的完整安装包。';
#endif
end;
