#define AppName "TETRAVY Defensive Edition"
#define AppVersion "1.0.8"
#define AppExe "TETRAVY-Defensive.exe"

#if !FileExists("dist\TETRAVY-Defensive\" + AppExe)
#error "Build and test the defensive application before compiling the installer."
#endif

[Setup]
AppId={{B308A79F-E8F5-4E94-B52A-472F22117E22}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} Alpha {#AppVersion}
DefaultDirName={localappdata}\Programs\TETRAVY-Defensive
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=release
OutputBaseFilename=TETRAVY_Defensive_Alpha_1.0.8_Windows_x64_Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={app}\{#AppExe}
CloseApplications=yes
RestartApplications=no
SetupLogging=yes

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; Flags: unchecked

[Files]
Source: "dist\TETRAVY-Defensive\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExe}"; WorkingDir: "{app}"
Name: "{group}\Uninstall {#AppName}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; WorkingDir: "{app}"; Tasks: desktopicon
