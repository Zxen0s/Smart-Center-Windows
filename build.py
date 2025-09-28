#!/usr/bin/env python3
"""
Build script for Smart Center Windows application.
This script creates a professional installer using Inno Setup.

Based on: Center-Windows by Enrique Rodrigues (Basi)
Author: Zxen0s
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        return False

def clean_build():
    """Clean previous build artifacts."""
    # Remove build directories silently
    dirs_to_clean = ['build', 'dist', '__pycache__', 'installer_files', 'Output']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
    
    # Remove .spec files silently
    for spec_file in Path('.').glob('*.spec'):
        spec_file.unlink()

def install_dependencies():
    """Install required dependencies."""
    # Install PyInstaller silently
    try:
        subprocess.run(["pip", "install", "pyinstaller"], capture_output=True, check=True)
    except subprocess.CalledProcessError:
        return False
    
    # Install project dependencies silently
    try:
        subprocess.run(["pip", "install", "-r", "requirements.txt"], capture_output=True, check=True)
    except subprocess.CalledProcessError:
        return False
    
    return True

def create_executable():
    """Create executable using PyInstaller."""
    # PyInstaller command
    cmd = [
        "pyinstaller",
        "--onefile",                    # Single executable file
        "--windowed",                   # No console window
        "--name=Smart Center Windows",  # Executable name
        "--icon=icon.ico",              # Application icon
        "--add-data=icon.ico;.",        # Include icon file
        "--hidden-import=pystray",      # Ensure pystray is included
        "--hidden-import=PIL",          # Ensure PIL is included
        "--hidden-import=winreg",       # Ensure winreg is included
        "--hidden-import=ctypes",       # Ensure ctypes is included
        "--hidden-import=psutil",       # Ensure psutil is included
        "Smart-Center-Windows.py"       # Main script
    ]
    
    # Use subprocess.run instead of shell command to handle spaces properly
    try:
        import subprocess
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e.stderr}")
        return False
    except Exception as e:
        print(f"❌ Build failed: {e}")
        return False

def prepare_installer_files():
    """Prepare files for Inno Setup installer."""
    # Create installer directory
    installer_dir = Path("installer_files")
    installer_dir.mkdir(exist_ok=True)
    
    # Copy executable
    exe_source = Path("dist/Smart Center Windows.exe")
    exe_dest = installer_dir / "Smart Center Windows.exe"
    if not exe_source.exists():
        return False
    
    shutil.copy2(exe_source, exe_dest)
    
    # Copy additional files
    files_to_copy = [
        ("icon.ico", "icon.ico"),
        ("README.md", "README.md"),
        ("LICENSE", "LICENSE")
    ]
    
    for source, dest in files_to_copy:
        if Path(source).exists():
            shutil.copy2(source, installer_dir / dest)
    
    return True

def create_installer():
    """Create installer using Inno Setup."""
    # Check if Inno Setup is installed
    inno_paths = [
        r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe",
        r"C:\Program Files\Inno Setup 6\ISCC.exe",
        r"C:\Program Files (x86)\Inno Setup 5\ISCC.exe",
        r"C:\Program Files\Inno Setup 5\ISCC.exe"
    ]
    
    inno_exe = None
    for path in inno_paths:
        if os.path.exists(path):
            inno_exe = path
            break
    
    if not inno_exe:
        print("❌ Inno Setup not found. Please install from: https://jrsoftware.org/isinfo.php")
        return False
    
    # Run Inno Setup silently
    try:
        subprocess.run([inno_exe, "install_script.iss"], capture_output=True, check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def main():
    """Main build process."""
    # Set console size if running directly
    try:
        import os
        os.system("mode con cols=40 lines=10")
        os.system("cls")
    except:
        pass
    
    print("🚀 Building Smart Center Windows Installer...")
    
    # Clean previous builds
    clean_build()
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Build failed: Could not install dependencies")
        return False
    
    # Create executable
    if not create_executable():
        print("❌ Build failed: Could not create executable")
        return False
    
    # Prepare installer files
    if not prepare_installer_files():
        print("❌ Build failed: Could not prepare installer files")
        return False
    
    # Create installer
    if not create_installer():
        print("❌ Build failed: Could not create installer")
        return False
    
    # Clean up intermediate files
    try:
        if Path("dist").exists():
            shutil.rmtree("dist")
        if Path("installer_files").exists():
            shutil.rmtree("installer_files")
        if Path("build").exists():
            shutil.rmtree("build")
        for spec_file in Path(".").glob("*.spec"):
            spec_file.unlink()
    except Exception:
        pass
    
    print("✅ Installer created successfully!")
    print("📁 Location: Output/Smart Center Windows Setup.exe")

if __name__ == "__main__":
    main()
