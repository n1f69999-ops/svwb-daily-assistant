#define Product "影之诗日常助手"
#define Version "1.0.0-beta.2"
#include "baseline.iss"
[Setup]
AppId=SVWB-Daily-About-Patch
AppName={#Product} · 界面更新
AppVersion={#Version}
DefaultDirName={localappdata}\Programs\SVWB-Daily-beta
DisableDirPage=yes
DisableProgramGroupPage=yes
UsePreviousAppDir=no
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
MinVersion=10.0
WizardStyle=modern
Uninstallable=no
CreateUninstallRegKey=no
CreateAppDir=yes
AppMutex=SVWB-Daily-beta
SetupMutex=SVWB-Daily-Installing-beta
CloseApplications=no
RestartApplications=no
OutputDir=out
OutputBaseFilename=SVWB-Daily-Update
Compression=lzma2/fast
SolidCompression=yes
InfoBeforeFile=BEFORE.txt
[Languages]
#ifdef ChineseMessages
Name: "zh"; MessagesFile: "{#ChineseMessages}"
#else
Name: "en"; MessagesFile: "compiler:Default.isl"
#endif
[Files]
Source: "daily-app\daily_ui.py"; DestDir: "{app}\daily-app"; Flags: ignoreversion
Source: "CREDITS.md"; DestDir: "{app}\notices"; Flags: ignoreversion
Source: "Fluent-LICENSE.txt"; DestDir: "{app}\notices"; Flags: ignoreversion
Source: "release.json"; DestDir: "{app}"; Flags: ignoreversion
[Code]
function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  Base: String;
begin
  Result := '此更新仅适用于 Windows x64 的 1.0.0-beta.1 完整安装版。未发现匹配的安装，未修改文件。';
  Base := ExpandConstant('{app}\');
  Log('Checking ' + Base);
  if not FileExists(Base+'Daily.exe') or not FileExists(Base+'python\pythonw.exe')
    or not FileExists(Base+'daily-app\daily_ui.py') or not FileExists(Base+'release.json')
    or not FileExists(Base+'edition.txt') or not FileExists(Base+'runtime.txt') then exit;
  if (GetSHA256OfFile(Base+'release.json') <> '{#HashRelease}')
    or (GetSHA256OfFile(Base+'daily-app\daily_ui.py') <> '{#HashUI}')
    or (GetSHA256OfFile(Base+'edition.txt') <> '{#HashEdition}')
    or (GetSHA256OfFile(Base+'runtime.txt') <> '{#HashRuntime}') then exit;
  Result := '';
end;
