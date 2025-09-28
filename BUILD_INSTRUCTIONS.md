# Smart Center Windows v1.0 Build Instructions

This guide will help you build Smart Center Windows into a professional installer.

**Author**: Zxen0s  
**GitHub**: https://github.com/Zxen0s/Smart-Center-Windows

**Based on**: Center-Windows by Enrique Rodrigues (Basi)  
**Original**: https://github.com/Basiiii/Center-Windows

## Prerequisites

1. **Python 3.7+** - Download from [python.org](https://python.org)
2. **Inno Setup** - Download from [jrsoftware.org](https://jrsoftware.org/isinfo.php)
3. **Git** (optional) - For version control

## Quick Build

### Option 1: Using Batch File (Easiest)
1. Double-click `build.bat`
2. Wait for the build to complete
3. Find your installer in the `Output` folder

### Option 2: Using Python Script
1. Open Command Prompt in the project directory
2. Run: `python build.py`
3. Find your installer in the `Output` folder

## What Gets Created

After a successful build, you'll have:

- **`Output/Smart Center Windows Setup.exe`** - Professional installer
- **`installer_files/`** - Temporary files used by the installer

## Build Process Details

The build script automatically:

1. **Cleans** previous build artifacts
2. **Installs** PyInstaller and dependencies
3. **Creates** a single executable file
4. **Prepares** files for the installer
5. **Creates** the final installer using Inno Setup

## Installer Features

The generated installer includes:

- ✅ **Professional installation experience**
- ✅ **Uninstaller** - Clean removal from Add/Remove Programs
- ✅ **Desktop shortcut** (optional)
- ✅ **Startup integration** (optional)
- ✅ **All dependencies included** - No Python required
- ✅ **Proper Windows integration**
- ✅ **Custom icon** throughout the system

## Troubleshooting

### Python Not Found
- Make sure Python is installed and added to PATH
- Try running `python --version` in Command Prompt

### Inno Setup Not Found
- Install Inno Setup from the official website
- The script looks for common installation paths:
  - `C:\Program Files\Inno Setup 6\ISCC.exe`
  - `C:\Program Files (x86)\Inno Setup 6\ISCC.exe`
  - `C:\Program Files\Inno Setup 5\ISCC.exe`
  - `C:\Program Files (x86)\Inno Setup 5\ISCC.exe`

### Build Fails
- Check that all files are present (Smart-Center-Windows.py, icon.ico, etc.)
- Make sure you have write permissions in the directory
- Try running as Administrator

### Executable Doesn't Work
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check that the icon.ico file exists

## Manual Build (Advanced)

If the automated build fails, you can build manually:

1. **Install PyInstaller:**
   ```bash
   pip install pyinstaller
   ```

2. **Create executable:**
   ```bash
   pyinstaller --onefile --windowed --name="Smart Center Windows" --icon=icon.ico --add-data="icon.ico;." --hidden-import=pystray --hidden-import=PIL --hidden-import=winreg --hidden-import=ctypes --hidden-import=psutil Smart-Center-Windows.py
   ```

3. **Create installer:**
   - Copy `dist/Smart Center Windows.exe` to `installer_files/`
   - Copy `icon.ico`, `README.md`, `LICENSE` to `installer_files/`
   - Open Inno Setup
   - Load `install_script.iss`
   - Compile the script

## Distribution

### Professional Installer
- Share `Output/Smart Center Windows Setup.exe`
- Users get a professional installation experience
- Includes uninstaller and proper Windows integration
- All dependencies are included

## File Structure After Build

```
Smart-Center-Windows/
├── build.py                 # Build script
├── build.bat               # Quick build batch file
├── Smart-Center-Windows.py # Main application
├── icon.ico               # Application icon
├── install_script.iss     # Inno Setup script
├── requirements.txt       # Python dependencies
├── installer_files/       # Temporary files for installer
│   ├── Smart Center Windows.exe
│   ├── icon.ico
│   ├── README.md
│   └── LICENSE
└── Output/               # Final installer
    └── Smart Center Windows Setup.exe
```

## Support

If you encounter issues:
1. Check this troubleshooting guide
2. Ensure all prerequisites are installed
3. Try running as Administrator
4. Check the console output for specific error messages
