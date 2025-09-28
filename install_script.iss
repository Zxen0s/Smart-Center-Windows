; Smart Center Windows Installer Script
; Created for Smart Center Windows application

[Setup]
AppName=Smart Center Windows
AppVersion=1.0
AppVerName=Smart Center Windows 1.0
AppPublisher=Zxen0s
AppPublisherURL=https://github.com/Zxen0s/Smart-Center-Windows
AppSupportURL=https://github.com/Zxen0s/Smart-Center-Windows
AppUpdatesURL=https://github.com/Zxen0s/Smart-Center-Windows
AppCopyright=Copyright (C) 2025 Zxen0s
VersionInfoVersion=1.0.0.0
VersionInfoCompany=Zxen0s
VersionInfoDescription=Smart Center Windows - Enhanced window centering utility
VersionInfoProductName=Smart Center Windows
VersionInfoProductVersion=1.0.0.0
DefaultDirName={autopf}\Smart Center Windows
DefaultGroupName=Smart Center Windows
DisableProgramGroupPage=yes
DisableReadyPage=no
DisableFinishedPage=no
OutputDir=Output
OutputBaseFilename=Smart Center Windows Setup
SetupIconFile=icon.ico
UninstallDisplayIcon={app}\Smart Center Windows.exe
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a &desktop icon"; GroupDescription: "Additional icons:"; Flags: unchecked
Name: "startup"; Description: "Start Smart Center Windows with Windows"; GroupDescription: "Startup options:"; Flags: checkedonce

[Files]
Source: "installer_files\Smart Center Windows.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "installer_files\icon.ico"; DestDir: "{app}"; Flags: ignoreversion
Source: "installer_files\README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "installer_files\LICENSE"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Smart Center Windows"; Filename: "{app}\Smart Center Windows.exe"; IconFilename: "{app}\icon.ico"
Name: "{group}\Uninstall Smart Center Windows"; Filename: "{uninstallexe}"
Name: "{userdesktop}\Smart Center Windows"; Filename: "{app}\Smart Center Windows.exe"; IconFilename: "{app}\icon.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\Smart Center Windows.exe"; Description: "Launch Smart Center Windows"; Flags: nowait postinstall skipifsilent

[Registry]
Root: "HKCU"; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "SmartCenterWindows"; ValueData: "{app}\Smart Center Windows.exe"; Flags: uninsdeletevalue; Tasks: startup

[UninstallDelete]
Type: files; Name: "{app}\Smart Center Windows.exe"
Type: files; Name: "{app}\icon.ico"
Type: files; Name: "{app}\README.md"
Type: files; Name: "{app}\LICENSE"
Type: filesandordirs; Name: "{app}"

[UninstallRun]
Filename: "taskkill"; Parameters: "/F /IM ""Smart Center Windows.exe"""; Flags: runhidden

[Code]
function InitializeSetup(): Boolean;
var
    ResultCode: Integer;
    ProcessFound: Boolean;
begin
    Result := True;
    ProcessFound := False;
    
    // Check if Smart Center Windows is running by process name
    if Exec('tasklist', '/FI "IMAGENAME eq Smart Center Windows.exe" /FO CSV | findstr /C:"Smart Center Windows.exe"', '', SW_HIDE, ewWaitUntilTerminated, ResultCode) then
    begin
        if ResultCode = 0 then
            ProcessFound := True;
    end;
    
    // If process is found during installation, ask to close it
    if ProcessFound then
    begin
        if MsgBox('Smart Center Windows is currently running and needs to be closed for installation. Close it automatically?', mbConfirmation, MB_YESNO) = IDYES then
        begin
            // Force terminate the process
            if not Exec('taskkill', '/F /IM "Smart Center Windows.exe"', '', SW_HIDE, ewWaitUntilTerminated, ResultCode) then
            begin
                // If taskkill fails, show error and let user decide
                if MsgBox('Unable to automatically close Smart Center Windows. Please close it manually and try again, or continue anyway.', mbConfirmation, MB_YESNO) = IDNO then
                    Result := False;
            end
            else
            begin
                // Wait a moment for the process to fully terminate
                Sleep(1000);
            end;
        end
        else
        begin
            if MsgBox('Please close Smart Center Windows manually before continuing. Continue installation anyway?', mbConfirmation, MB_YESNO) = IDNO then
                Result := False;
        end;
    end;
end;

function InitializeUninstall(): Boolean;
var
    ResultCode: Integer;
    ProcessFound: Boolean;
    I: Integer;
begin
    Result := True;
    ProcessFound := False;
    
    // Check if Smart Center Windows is running by process name
    if Exec('tasklist', '/FI "IMAGENAME eq Smart Center Windows.exe" /FO CSV | findstr /C:"Smart Center Windows.exe"', '', SW_HIDE, ewWaitUntilTerminated, ResultCode) then
    begin
        if ResultCode = 0 then
            ProcessFound := True;
    end;
    
    // If process is found, try to terminate it
    if ProcessFound then
    begin
        if MsgBox('Smart Center Windows is currently running and will be closed automatically to complete the uninstallation. Continue?', mbConfirmation, MB_YESNO) = IDYES then
        begin
            // Force terminate the process multiple times to ensure it's closed
            for I := 1 to 3 do
            begin
                Exec('taskkill', '/F /IM "Smart Center Windows.exe"', '', SW_HIDE, ewWaitUntilTerminated, ResultCode);
                Sleep(500);
            end;
            
            // Wait longer for the process to fully terminate and release file handles
            Sleep(2000);
            
            // Final check - if still running, warn user
            if Exec('tasklist', '/FI "IMAGENAME eq Smart Center Windows.exe" /FO CSV | findstr /C:"Smart Center Windows.exe"', '', SW_HIDE, ewWaitUntilTerminated, ResultCode) then
            begin
                if ResultCode = 0 then
                begin
                    if MsgBox('Smart Center Windows is still running. Some files may not be removed completely. Continue anyway?', mbConfirmation, MB_YESNO) = IDNO then
                        Result := False;
                end;
            end;
        end
        else
        begin
            Result := False;
        end;
    end;
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
    ResultCode: Integer;
begin
    if CurUninstallStep = usPostUninstall then
    begin
        // Final cleanup: try to remove any remaining files after a delay
        Sleep(1000);
        
        // Force delete any remaining files in the installation directory
        Exec('cmd', '/C "rmdir /S /Q "' + ExpandConstant('{app}') + '" 2>nul"', '', SW_HIDE, ewWaitUntilTerminated, ResultCode);
        
        // Clean up registry entries for settings (optional - user may want to keep preferences)
        // Uncomment the next line if you want to remove user settings too:
        // Exec('reg', 'delete "HKCU\Software\SmartCenterWindows" /f', '', SW_HIDE, ewWaitUntilTerminated, ResultCode);
    end;
end;
