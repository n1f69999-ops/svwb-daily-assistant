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
DisableDirPage=yes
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
[Dirs]
Name: "{app}\work\maa-readonly-deps\maa\bin\plugins"
[Files]
#if Kind == "Setup"
Source: "{#Payload}\runtime\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs
#endif
Source: "{#Payload}\client\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs
[Icons]
Name: "{userprograms}\{#Title}"; Filename: "{app}\Daily.exe"; Check: not IsProbe
Name: "{userdesktop}\{#Title}"; Filename: "{app}\Daily.exe"; Check: not IsProbe
[Run]
Filename: "{app}\Daily.exe"; Description: "打开{#Title}"; Flags: nowait postinstall skipifsilent; Check: not IsProbe
[Code]
function IsProbe(): Boolean;
begin
  Result := ExpandConstant('{param:SVWBPROBE|0}') = '1';
end;
function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  Identity, Runtime: AnsiString;
begin
  Result := '';
  if FileExists(ExpandConstant('{app}\Daily.exe')) then
    if not LoadStringFromFile(ExpandConstant('{app}\edition.txt'), Identity)
        or (Identity <> '{#Identity}') then
    begin
      Result := '已安装版本与当前通道或签名不一致，请使用对应版本。';
      exit;
    end;
#if Kind == "Update"
  if not LoadStringFromFile(ExpandConstant('{app}\runtime.txt'), Runtime)
    or (Runtime <> '{#Runtime}') or not FileExists(ExpandConstant('{app}\python\pythonw.exe'))
    or not FileExists(ExpandConstant('{app}\Daily.exe')) then
    Result := '需要先安装对应通道的完整安装包。';
#endif
end;
