# Smart Center Windows v1.0

**Smart Center Windows** is an enhanced window centering utility for Windows that automatically centers new windows with intelligent taskbar detection. This improved version provides a professional, flash-free centering experience with advanced features not found in basic centering tools.

**Author**: Zxen0s  
**GitHub**: https://github.com/Zxen0s/Smart-Center-Windows

**Based on**: Center-Windows by Enrique Rodrigues (Basi)  
**Original**: https://github.com/Basiiii/Center-Windows

## ✨ Features

- **🎯 Smart Taskbar-Aware Centering**: Automatically detects taskbar position and centers windows in the visible workspace
- **⚡ Flash-Free Movement**: Smooth window positioning without visual glitches
- **🎨 Dynamic System Tray Menu**: Real-time status updates with checkmarks and theme indicators
- **🔍 Advanced Taskbar Detection**: Multiple detection methods for reliable taskbar positioning
- **🌙 Theme Detection**: Automatically adapts to Windows dark/light theme
- **📦 Professional Installer**: Clean installation with uninstaller and startup options
- **⚙️ Toggle Controls**: Easy enable/disable via system tray menu

## 🚀 Installation

### Option 1: Professional Installer (Recommended)

Download the precompiled installer from the [Releases](https://github.com/Zxen0s/Smart-Center-Windows/releases) page.

1. **Download Installer**:
   - Navigate to the [Releases](https://github.com/Zxen0s/Smart-Center-Windows/releases) page
   - Download the latest `Smart Center Windows Setup.exe` installer

2. **Install the Application**:
   - Double-click on the installer file (`Smart Center Windows Setup.exe`)
   - Follow the on-screen instructions to complete the installation
   - Choose optional features like desktop shortcut and startup integration

3. **Run the Application**:
   - Once installed, Smart Center Windows will start automatically
   - Look for the system tray icon to access controls

### Option 2: Manual Compilation (Advanced)

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/Zxen0s/Smart-Center-Windows.git
   cd Smart-Center-Windows
   ```

2. **Create a Virtual Environment** (optional but recommended):

  ```sh
    python -m venv venv
  ```

3. **Activate the Virtual Environment**:

  ```cmd
    venv\Scripts\activate
  ```

4. **Install Dependencies**:

  ```sh
  pip install -r requirements.txt
  ```
  
5. **Run the Application**:
   ```bash
   python Smart-Center-Windows.py
   ```

6. **Build Installer** (Optional):
   ```bash
   python build.py
   ```

## 🎮 Usage

Once the application is running, it will automatically monitor for new windows and center them intelligently. The application runs silently in the background and can be controlled via the system tray icon.

### System Tray Menu

- **✓ Smart centering (ON)** / **✗ Smart centering (OFF)**: Toggle smart taskbar-aware centering
- **Github Repo**: Open the project repository
- **Donate**: Support the project
- **Quit**: Exit the application

### Smart Features

- **Automatic Taskbar Detection**: Detects if taskbar is visible or auto-hidden
- **Flash-Free Movement**: Windows move smoothly without visual glitches
- **Theme Adaptation**: Automatically adapts to Windows dark/light theme
- **Real-Time Status**: System tray menu shows current status with checkmarks

## How It Works

### Main Components

1. **Window Monitoring**: Continuously checks for new windows and centers them if they are not in the ignore list.
2. **System Tray Icon**: Provides an interface for users to interact with the application.

### Key Functions

- `get_process_name_from_hwnd(hwnd)`: Retrieves the name of the process associated with a given window handle.
- `get_window_title_from_hwnd(hwnd)`: Retrieves the title of the window associated with a given window handle.
- `center_window(window)`: Centers a given window on the screen.
- `on_quit_callback(sysTrayIcon)`: Stops the application and exits the monitoring loop.
- `monitor_windows()`: Main loop for monitoring and centering windows.
- `initialize_sys_tray_and_monitoring()`: Initializes the system tray icon and starts the window monitoring loop.

## License

This project is licensed under the GPL-3.0 License. See the `LICENSE` file for more details.

## Acknowledgments

- [pygetwindow](https://pypi.org/project/PyGetWindow/)
- [psutil](https://pypi.org/project/psutil/)
- [pyautogui](https://pypi.org/project/PyAutoGUI/)
- [infi.systray](https://pypi.org/project/infi.systray/)
