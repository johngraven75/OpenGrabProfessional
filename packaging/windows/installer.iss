; Inno Setup script for OpenGrab Professional (Windows desktop edition).
; Compile with Inno Setup 6:  ISCC packaging\windows\installer.iss
; Expects the PyInstaller onedir output at ..\..\dist\OpenGrabProfessional\.

#define MyAppName "OpenGrab Professional"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Johnathan LeCorn"
#define MyAppExeName "OpenGrabProfessional.exe"

[Setup]
AppId={{1F94ED77-FC1F-4F8F-A563-2F18A1E8A771}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
OutputDir=..\..\dist
OutputBaseFilename=OpenGrabProfessional-Setup-{#MyAppVersion}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
ArchitecturesInstallIn64BitMode=x64compatible

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; \
  GroupDescription: "Additional shortcuts:"

[Files]
Source: "..\..\dist\OpenGrabProfessional\*"; DestDir: "{app}"; \
  Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{group}\Uninstall {#MyAppName}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; \
  Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; \
  Description: "Launch {#MyAppName}"; \
  Flags: nowait postinstall skipifsilent
