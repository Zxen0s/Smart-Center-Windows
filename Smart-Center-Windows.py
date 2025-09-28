"""
Smart Center Windows v1.0
Enhanced window centering utility for Windows with intelligent taskbar-aware positioning.

Author: Zxen0s
GitHub: https://github.com/Zxen0s/Smart-Center-Windows
Description: Automatically centers new windows on Windows with smart taskbar detection,
            flash-free movement, and professional system tray integration.

Based on: Center-Windows by Enrique Rodrigues (Basi)
Original: https://github.com/Basiiii/Center-Windows

Features:
- Smart taskbar-aware centering
- Flash-free window movement
- Dynamic system tray menu
- Theme detection
- Professional installer
- Multiple taskbar detection methods
- Enhanced taskbar detection algorithms
- Improved system tray integration
"""

import ctypes
import os
import sys
import time
import webbrowser
import psutil
import pygetwindow as gw
import pyautogui
import threading
from pystray import MenuItem as item, Icon, Menu
from PIL import Image

# Constants
SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()  # Screen dimensions

# Work area constants (excluding taskbar)
WORK_AREA_WIDTH = ctypes.windll.user32.GetSystemMetrics(78)  # SM_CXWORKAREA
WORK_AREA_HEIGHT = ctypes.windll.user32.GetSystemMetrics(79)  # SM_CYWORKAREA
WORK_AREA_LEFT = ctypes.windll.user32.GetSystemMetrics(76)  # SM_XWORKAREA
WORK_AREA_TOP = ctypes.windll.user32.GetSystemMetrics(77)  # SM_YWORKAREA

# Taskbar detection
TASKBAR_HEIGHT = 40  # Standard taskbar height in pixels
TASKBAR_OFFSET = 50  # Offset to move windows up when taskbar is visible

# Global Variables
running = True  # Controls the main loop execution
quit_event = threading.Event()  # Signals application exit
use_work_area = True  # Whether to use work area (excluding taskbar) for centering (loaded from settings)
app = None  # Global app instance
ignore_list = [  # List of window titles to ignore
    "Task Switching",
    "PopupHost",
    "Start",
    "Search",
    "Cortana",
    "Task Manager",
    "Notification Center",
    "Volume Mixer",
    "LockApp",
    "Windows Shell Experience Host",
    "On-Screen Keyboard",
    "System tray overflow window."
]

hover_text = "Smart Center Windows"  # Text displayed when hovering over the system tray icon

# Registry key for storing application settings
REGISTRY_KEY = r"Software\SmartCenterWindows"

def load_settings():
    """
    Loads application settings from Windows registry.
    
    Returns:
    dict: Dictionary containing loaded settings with default values for missing keys.
    """
    try:
        import winreg
        
        # Try to open the registry key
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, REGISTRY_KEY) as key:
            settings = {}
            
            # Load smart centering setting
            try:
                value, _ = winreg.QueryValueEx(key, "SmartCentering")
                settings['use_work_area'] = bool(value)
            except FileNotFoundError:
                settings['use_work_area'] = True  # Default value
            
            return settings
            
    except FileNotFoundError:
        # Registry key doesn't exist, return defaults
        print("No saved settings found, using defaults")
        return {'use_work_area': True}
    except Exception as e:
        print(f"Error loading settings: {e}")
        return {'use_work_area': True}

def save_settings():
    """
    Saves current application settings to Windows registry.
    """
    try:
        import winreg
        
        # Create or open the registry key
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, REGISTRY_KEY) as key:
            # Save smart centering setting
            winreg.SetValueEx(key, "SmartCentering", 0, winreg.REG_DWORD, int(use_work_area))
            
        print(f"Settings saved: Smart centering = {use_work_area}")
        
    except Exception as e:
        print(f"Error saving settings: {e}")

def get_process_name_from_hwnd(hwnd):
    """
    Retrieves the name of the process associated with a given window handle (HWND).

    Parameters:
    hwnd (int): The window handle (HWND) for which to retrieve the process name.

    Returns:
    str: The name of the process associated with the given HWND.
         Returns "Unknown Process" if the process cannot be found or accessed,
         and "Access Denied" if access to the process information is denied.

    Raises:
    Exception: Any other exception encountered during the retrieval process will be caught,
               logged, and result in returning "Unknown Process".
    """
    try:
        process_id = ctypes.c_ulong()
        pid = process_id.value
        p = psutil.Process(pid)
        
        process_name = p.name()
        return process_name
    except psutil.NoSuchProcess:
        return "Unknown Process"
    except psutil.AccessDenied:
        return "Access Denied"
    except Exception as e:
        # print(f"Error getting process name for HWND {hwnd}: {e}")
        return "Unknown Process"

def get_window_title_from_hwnd(hwnd):
    """
    Retrieves the title of the window associated with a given window handle (HWND).

    Parameters:
    hwnd (int): The window handle (HWND) for which to retrieve the window title.

    Returns:
    str: The title of the window associated with the given HWND.
         Returns "Unknown Title" if an error occurs during the retrieval process.

    Raises:
    Exception: Any exception encountered during the retrieval process will be caught,
               logged, and result in returning "Unknown Title".
    """
    try:
        # Get the window title
        window_title = ctypes.create_string_buffer(512)
        ctypes.windll.user32.GetWindowTextA(hwnd, window_title, len(window_title))
        
        title_string = window_title.value.decode()
        return title_string
    except Exception as e:
        print(f"Error getting window title for HWND {hwnd}: {e}")
        return "Unknown Title"

def is_taskbar_visible():
    """
    Detects if the Windows taskbar is visible (not auto-hidden).
    Uses multiple detection methods for better reliability.
    
    Returns:
    bool: True if taskbar is visible, False if auto-hidden or not detected.
    """
    try:
        # Method 1: Check work area vs screen area
        height_diff = SCREEN_HEIGHT - WORK_AREA_HEIGHT
        if height_diff > 10:
            print(f"Taskbar detected via work area difference: {height_diff} pixels")
            return True
        
        # Method 2: Check taskbar window visibility
        taskbar_hwnd = ctypes.windll.user32.FindWindowW("Shell_TrayWnd", None)
        if taskbar_hwnd:
            is_visible = ctypes.windll.user32.IsWindowVisible(taskbar_hwnd)
            if is_visible:
                print("Taskbar detected via window visibility")
                return True
        
        # Method 3: Check if taskbar is at bottom (most common case)
        # Look for taskbar window and check its position
        if taskbar_hwnd:
            rect = ctypes.wintypes.RECT()
            ctypes.windll.user32.GetWindowRect(taskbar_hwnd, ctypes.byref(rect))
            taskbar_bottom = rect.bottom
            # If taskbar is at the bottom of screen, it's likely visible
            if taskbar_bottom >= SCREEN_HEIGHT - 5:  # 5 pixel tolerance
                print(f"Taskbar detected at bottom: {taskbar_bottom} (screen: {SCREEN_HEIGHT})")
                return True
        
        print("No taskbar detected - assuming auto-hidden or side-positioned")
        return False
    except Exception as e:
        print(f"Error detecting taskbar visibility: {e}")
        return False

def center_window(window):
    """
    Centers a given window on the screen if it's not maximized.
    
    Parameters:
    - window: The window object to be centered. This should be an instance of a class
              that has attributes like `size` and methods like `moveTo`.
    
    This function calculates the new position for the window so that it is centered on the screen,
    taking into account both the screen dimensions and the window's own dimensions.
    """
    # Check if the window is maximized
    if window.isMaximized:
        return  # Do not center the window if it's maximized

    # Retrieve the width and height of the window
    window_width, window_height = window.size

    # Smart centering: detect taskbar and adjust accordingly
    taskbar_visible = is_taskbar_visible()
    
    if use_work_area:
        # Check if work area API is actually working (different from screen)
        work_area_working = (WORK_AREA_HEIGHT < SCREEN_HEIGHT - 10) or (WORK_AREA_LEFT > 0) or (WORK_AREA_TOP > 0)
        
        if work_area_working:
            # Use work area when it's actually different from screen
            screen_width = WORK_AREA_WIDTH
            screen_height = WORK_AREA_HEIGHT
            screen_left = WORK_AREA_LEFT
            screen_top = WORK_AREA_TOP
            print(f"Using work area API: {screen_width}x{screen_height} at ({screen_left}, {screen_top})")
        else:
            # Work area API not working, use manual adjustment
            screen_width = SCREEN_WIDTH
            screen_height = SCREEN_HEIGHT - TASKBAR_OFFSET  # Move up to account for taskbar
            screen_left = 0
            screen_top = 0
            print(f"Work area API not working, using manual adjustment: {screen_width}x{screen_height}")
    else:
        # Use full screen
        screen_width = SCREEN_WIDTH
        screen_height = SCREEN_HEIGHT
        screen_left = 0
        screen_top = 0
        print(f"Using full screen: {screen_width}x{screen_height}")

    # Calculate the new x and y coordinates for the top-left corner of the window
    new_x = screen_left + (screen_width - window_width) // 2
    new_y = screen_top + (screen_height - window_height) // 2
    
    print(f"Taskbar visible: {taskbar_visible}, Centering window {window_width}x{window_height} at ({new_x}, {new_y})")

    # Use SetWindowPos to move window without flash
    # SWP_NOACTIVATE | SWP_NOSIZE | SWP_NOZORDER = 0x0010 | 0x0001 | 0x0004 = 0x0015
    ctypes.windll.user32.SetWindowPos(
        window._hWnd, 
        0,  # hWndInsertAfter (HWND_TOP = 0)
        new_x, 
        new_y, 
        0,  # cx (width - not changing)
        0,  # cy (height - not changing)
        0x0015  # uFlags: SWP_NOACTIVATE | SWP_NOSIZE | SWP_NOZORDER
    )

def on_quit():
    """
    Stops the application by setting the global running flag to False and signaling the main thread to exit.
    """
    global running
    running = False  # Stop the loop
    quit_event.set()  # Signal the main thread to exit
    icon.stop()  # Stop the system tray icon

def monitor_windows():
    """
    Main loop for monitoring and adjusting window positions based on certain criteria.

    This function continuously checks for new windows, centers them if they meet the criteria,
    and adds their handles to a set of known windows to avoid reprocessing.
    """
    global running

    while running:
        # Sleep for a short period to reduce CPU usage
        time.sleep(0.05)

        # Update the list of current windows
        current_windows = gw.getAllWindows()

        # Iterate through the current windows
        for window in current_windows:
            # Check if the window's handle is not in the set of existing HWNDs
            if window._hWnd not in existing_hwnds:
                try:
                    window_title = get_window_title_from_hwnd(window._hWnd)
                    if window_title and window_title not in ignore_list:
                        print(window_title)
                        # Only center the window if it's not maximized
                        if not window.isMaximized:
                            center_window(window)
                except Exception as e:
                    # Print an error message if an exception occurs
                    print(f"Error centering window '{window.title}': {e}")

                # Add the new window's handle to the set of existing HWNDs
                existing_hwnds.add(window._hWnd)

def open_github(sysTrayIcon=None):
    """
    Opens the Github repository URL.
    """
    webbrowser.open("https://github.com/Zxen0s/Smart-Center-Windows")

def open_donation(sysTrayIcon=None):
    """
    Opens the PayPal donation URL.
    """
    webbrowser.open("https://www.paypal.com/paypalme/basigraphics")

def toggle_work_area():
    """
    Toggles the smart taskbar-aware centering setting and saves it.
    """
    global use_work_area, icon
    use_work_area = not use_work_area
    status = "enabled" if use_work_area else "disabled"
    print(f"Smart taskbar-aware centering {status}")
    
    # Save the new setting to registry
    save_settings()
    
    # Force refresh work area dimensions
    global WORK_AREA_WIDTH, WORK_AREA_HEIGHT, WORK_AREA_LEFT, WORK_AREA_TOP
    WORK_AREA_WIDTH = ctypes.windll.user32.GetSystemMetrics(78)
    WORK_AREA_HEIGHT = ctypes.windll.user32.GetSystemMetrics(79)
    WORK_AREA_LEFT = ctypes.windll.user32.GetSystemMetrics(76)
    WORK_AREA_TOP = ctypes.windll.user32.GetSystemMetrics(77)
    
    # Check taskbar visibility
    taskbar_visible = is_taskbar_visible()
    
    print(f"Current work area: {WORK_AREA_WIDTH}x{WORK_AREA_HEIGHT} at ({WORK_AREA_LEFT}, {WORK_AREA_TOP})")
    print(f"Screen area: {SCREEN_WIDTH}x{SCREEN_HEIGHT}")
    print(f"Height difference: {SCREEN_HEIGHT - WORK_AREA_HEIGHT} pixels")
    print(f"Taskbar visible: {taskbar_visible}")
    
    if use_work_area:
        if taskbar_visible:
            print("✓ Will use work area (taskbar detected)")
        else:
            print("✓ Will use adjusted centering (taskbar auto-hidden)")
    else:
        print("✓ Will use standard full-screen centering")
    
    # Show current status in console for immediate feedback
    current_status = "[ON]" if use_work_area else "[OFF]"
    print(f"Current status: {current_status} Smart centering")
    print("=" * 50)
    
    # Show a visual indicator in the console
    theme_indicator = "🌙" if is_dark_theme() else "☀️"
    if use_work_area:
        print("🟢 Smart centering is now ENABLED")
        print("   Windows will be centered accounting for taskbar")
    else:
        print("🔴 Smart centering is now DISABLED") 
        print("   Windows will be centered on full screen")
    print(f"   Windows theme: {'Dark' if is_dark_theme() else 'Light'} {theme_indicator}")
    print("=" * 50)
    
    # Update the system tray menu
    update_menu()

def update_menu():
    """
    Updates the system tray menu with current state.
    """
    global icon
    if icon:
        icon.menu = create_menu()

def is_dark_theme():
    """
    Detects if Windows is using dark theme.
    """
    try:
        import winreg
        # Check Windows 10/11 theme setting
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as key:
            try:
                value, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
                return value == 0  # 0 = dark theme, 1 = light theme
            except FileNotFoundError:
                return False  # Default to light theme if key doesn't exist
    except:
        return False  # Default to light theme on error

def create_menu():
    """
    Creates the system tray menu with current state.
    """
    # Use clean, simple symbols without theme indicators
    if use_work_area:
        smart_text = "✓ Smart centering (ON)"
    else:
        smart_text = "✗ Smart centering (OFF)"
    
    return Menu(
        item("Github Repo", open_github),
        item("Donate", open_donation),
        Menu.SEPARATOR,
        item(smart_text, toggle_work_area),
        Menu.SEPARATOR,
        item("Quit", on_quit)
    )

def create_icon():
    """
    Creates the system tray icon.
    """
    try:
        # Get the directory where the executable or script is located
        if getattr(sys, 'frozen', False):
            # If running as PyInstaller bundle
            if hasattr(sys, '_MEIPASS'):
                # For PyInstaller with --add-data, files are in _MEIPASS
                icon_path = os.path.join(sys._MEIPASS, "icon.ico")
            else:
                # For PyInstaller without --add-data, use executable directory
                icon_path = os.path.join(os.path.dirname(sys.executable), "icon.ico")
        else:
            # If running as Python script
            icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon.ico")
        
        # Try to load the icon file from the determined path
        if os.path.exists(icon_path):
            image = Image.open(icon_path)
        else:
            # Fallback: try current directory (for backwards compatibility)
            image = Image.open("icon.ico")
    except Exception as e:
        print(f"Warning: Could not load icon file: {e}")
        # Create a simple icon if file not found
        image = Image.new('RGB', (64, 64), color='blue')
    
    return Icon("Smart Center Windows", image, hover_text, create_menu())

def initialize_sys_tray_and_monitoring():
    """
    Initializes the system tray icon and starts the window monitoring loop in a separate thread.
    
    Waits for the application to be signaled to quit via the quit_event.
    """
    global existing_hwnds, quit_event, icon, use_work_area
    
    # Load saved settings from registry
    settings = load_settings()
    use_work_area = settings['use_work_area']
    
    # Print startup status
    status = "enabled" if use_work_area else "disabled"
    print(f"Smart Center Windows v1.0 starting...")
    print(f"Smart taskbar-aware centering: {status}")
    print("=" * 50)
    
    # Initialize a set to keep track of existing window handles (HWNDs)
    existing_hwnds = set([w._hWnd for w in gw.getAllWindows()])
    
    # Create the system tray icon
    icon = create_icon()
    
    # Start the window monitoring loop in a separate thread
    loop_thread = threading.Thread(target=monitor_windows)
    loop_thread.start()
    
    # Start the system tray icon
    icon.run()
    
    # Wait for the quit event to be set, indicating the application should exit
    quit_event.wait()

# Call the function to start the application
initialize_sys_tray_and_monitoring()
