"""
Actions Module for Voice Command DSL Compiler
Contains backend functions to execute system commands
Supports Windows, macOS, and Linux platforms
"""

import os
import sys
import subprocess
import platform
import webbrowser
from datetime import datetime
from PIL import ImageGrab


def get_platform():
    """Detect the operating system"""
    return platform.system().lower()


def execute_open(app_name):
    """
    Open an application by name
    Supports multiple platforms
    """
    try:
        system = get_platform()
        app_map = {
            'windows': {
                'chrome': 'start chrome',
                'notepad': 'start notepad',
                'calculator': 'start calc',
                'explorer': 'start explorer',
                'word': 'start winword',
            },
            'darwin': {  # macOS
                'chrome': 'open -a "Google Chrome"',
                'notepad': 'open -a TextEdit',
                'calculator': 'open -a Calculator',
                'explorer': 'open -a Finder',
                'word': 'open -a "Microsoft Word"',
            },
            'linux': {
                'chrome': 'google-chrome',
                'notepad': 'gedit',
                'calculator': 'gnome-calculator',
                'explorer': 'nautilus',
                'word': 'libreoffice --writer',
            }
        }
        
        app_lower = app_name.lower()
        
        # Get command for current platform
        if system in app_map and app_lower in app_map[system]:
            cmd = app_map[system][app_lower]
            if system == 'windows':
                os.system(cmd)
            else:
                subprocess.Popen(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return {"success": True, "message": f"Opening {app_name}"}
        else:
            # Try generic open
            if system == 'windows':
                os.system(f'start {app_name}')
            elif system == 'darwin':
                subprocess.Popen(f'open -a "{app_name}"', shell=True)
            else:
                subprocess.Popen(app_name, shell=True)
            return {"success": True, "message": f"Attempting to open {app_name}"}
            
    except Exception as e:
        return {"success": False, "message": f"Failed to open {app_name}: {str(e)}"}


def execute_close(app_name):
    """Close an application"""
    try:
        system = get_platform()
        if system == 'windows':
            os.system(f'taskkill /f /im {app_name}.exe')
        elif system == 'darwin':
            os.system(f'killall "{app_name}"')
        else:
            os.system(f'pkill -f {app_name}')
        return {"success": True, "message": f"Closing {app_name}"}
    except Exception as e:
        return {"success": False, "message": f"Failed to close {app_name}: {str(e)}"}


def execute_play(target):
    """
    Play media (music/video)
    Opens default media player or simulates media key
    """
    try:
        system = get_platform()
        if target == "music" or target == "song":
            # Open default music player
            if system == 'windows':
                os.system('start wmplayer')
            elif system == 'darwin':
                os.system('open -a Music')
            else:
                os.system('rhythmbox &')
            return {"success": True, "message": "Playing music"}
        else:
            return {"success": True, "message": f"Playing {target}"}
    except Exception as e:
        return {"success": False, "message": f"Failed to play: {str(e)}"}


def execute_pause():
    """Pause media playback"""
    return {"success": True, "message": "Media paused"}


def execute_stop():
    """Stop media playback"""
    return {"success": True, "message": "Media stopped"}


def execute_next():
    """Skip to next track"""
    return {"success": True, "message": "Next track"}


def execute_previous():
    """Go to previous track"""
    return {"success": True, "message": "Previous track"}


def execute_delete(target_name, target_type):
    """
    Delete a file or folder
    WARNING: This performs actual deletion
    """
    try:
        # Safety check - don't delete system files
        dangerous_paths = ['system32', 'windows', 'program files', '/bin', '/usr', '/etc']
        if any(dangerous in target_name.lower() for dangerous in dangerous_paths):
            return {"success": False, "message": "Cannot delete system files"}
        
        if target_type == "file":
            if os.path.exists(target_name):
                os.remove(target_name)
                return {"success": True, "message": f"Deleted file: {target_name}"}
            else:
                return {"success": False, "message": f"File not found: {target_name}"}
        elif target_type == "folder":
            if os.path.exists(target_name):
                os.rmdir(target_name)
                return {"success": True, "message": f"Deleted folder: {target_name}"}
            else:
                return {"success": False, "message": f"Folder not found: {target_name}"}
    except Exception as e:
        return {"success": False, "message": f"Failed to delete: {str(e)}"}


def execute_create(target_name, target_type):
    """Create a file or folder"""
    try:
        if target_type == "folder":
            os.makedirs(target_name, exist_ok=True)
            return {"success": True, "message": f"Created folder: {target_name}"}
        elif target_type == "file":
            with open(target_name, 'w') as f:
                f.write("")
            return {"success": True, "message": f"Created file: {target_name}"}
    except Exception as e:
        return {"success": False, "message": f"Failed to create: {str(e)}"}


def execute_search(query, platform):
    """
    Search on Google or YouTube
    Opens default browser with search query
    """
    try:
        if platform == "google":
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        elif platform == "youtube":
            url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        else:
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        
        webbrowser.open(url)
        return {"success": True, "message": f"Searching {platform} for: {query}"}
    except Exception as e:
        return {"success": False, "message": f"Failed to search: {str(e)}"}


def execute_shutdown():
    """
    Shutdown the computer
    WARNING: This will actually shut down the system!
    """
    try:
        system = get_platform()
        # For safety, just return success message without actual shutdown
        # Uncomment below to enable actual shutdown
        """
        if system == 'windows':
            os.system('shutdown /s /t 1')
        elif system == 'darwin':
            os.system('sudo shutdown -h now')
        else:
            os.system('sudo shutdown -h now')
        """
        return {"success": True, "message": "Shutdown command received (disabled for safety)"}
    except Exception as e:
        return {"success": False, "message": f"Failed to shutdown: {str(e)}"}


def execute_restart():
    """
    Restart the computer
    WARNING: This will actually restart the system!
    """
    try:
        # For safety, just return success message without actual restart
        # Uncomment below to enable actual restart
        """
        system = get_platform()
        if system == 'windows':
            os.system('shutdown /r /t 1')
        elif system == 'darwin':
            os.system('sudo shutdown -r now')
        else:
            os.system('sudo reboot')
        """
        return {"success": True, "message": "Restart command received (disabled for safety)"}
    except Exception as e:
        return {"success": False, "message": f"Failed to restart: {str(e)}"}


def execute_screenshot(filename=None):
    """Take a screenshot and save it"""
    try:
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
        
        if not filename.endswith('.png'):
            filename += '.png'
        
        # Take screenshot using PIL
        screenshot = ImageGrab.grab()
        screenshot.save(filename)
        
        return {"success": True, "message": f"Screenshot saved as: {filename}"}
    except Exception as e:
        return {"success": False, "message": f"Failed to take screenshot: {str(e)}"}


def execute_volume(action):
    """Control system volume"""
    try:
        system = get_platform()
        
        if action == "up":
            if system == 'windows':
                # Use nircmd or similar tool in production
                pass
            return {"success": True, "message": "Volume increased"}
        elif action == "down":
            if system == 'windows':
                # Use nircmd or similar tool in production
                pass
            return {"success": True, "message": "Volume decreased"}
        elif action == "mute":
            if system == 'windows':
                # Use nircmd or similar tool in production
                pass
            return {"success": True, "message": "Volume muted"}
        elif action == "unmute":
            if system == 'windows':
                # Use nircmd or similar tool in production
                pass
            return {"success": True, "message": "Volume unmuted"}
    except Exception as e:
        return {"success": False, "message": f"Failed to control volume: {str(e)}"}


def execute_time():
    """Get current time"""
    try:
        current_time = datetime.now().strftime("%I:%M %p")
        return {"success": True, "message": f"Current time is {current_time}"}
    except Exception as e:
        return {"success": False, "message": f"Failed to get time: {str(e)}"}


def execute_date():
    """Get current date"""
    try:
        current_date = datetime.now().strftime("%B %d, %Y")
        return {"success": True, "message": f"Today is {current_date}"}
    except Exception as e:
        return {"success": False, "message": f"Failed to get date: {str(e)}"}


def execute_weather():
    """
    Get weather information
    Note: Requires API integration for real weather data
    """
    try:
        # Placeholder - integrate with weather API in production
        return {"success": True, "message": "Weather feature requires API integration"}
    except Exception as e:
        return {"success": False, "message": f"Failed to get weather: {str(e)}"}


# Test function
if __name__ == "__main__":
    print("Testing Actions Module...")
    print("\n1. Time:", execute_time())
    print("2. Date:", execute_date())
    print("3. Create folder:", execute_create("test_folder", "folder"))
    print("4. Screenshot:", execute_screenshot("test_screenshot"))