"""
System control — shutdown, volume, screenshots etc.
"""

import os
import subprocess
import pyautogui
import datetime

def shutdown() -> str:
    """Shutdown the computer"""
    os.system("shutdown /s /t 5")
    return "Shutting down in 5 seconds Kriti! Bye bye! 💖"

def restart() -> str:
    """Restart the computer"""
    os.system("shutdown /r /t 5")
    return "Restarting in 5 seconds bestie!"

def sleep_system() -> str:
    """Put computer to sleep"""
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    return "Going to sleep! Goodnight Kriti! 🌙"

def lock_system() -> str:
    """Lock the screen"""
    os.system("rundll32.exe user32.dll,LockWorkStation")
    return "Locking your screen bestie! Stay safe! 🔒"

def take_screenshot() -> str:
    """Take a screenshot and save it"""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshot_{timestamp}.png"
    screenshot = pyautogui.screenshot()
    screenshot.save(filename)
    return f"Screenshot saved as {filename} Kriti! 📸"

def volume_up() -> str:
    """Increase volume"""
    for _ in range(5):
        pyautogui.press("volumeup")
    return "Volume up bestie! 🔊"

def volume_down() -> str:
    """Decrease volume"""
    for _ in range(5):
        pyautogui.press("volumedown")
    return "Volume down Kriti! 🔉"

def mute_volume() -> str:
    """Mute/unmute volume"""
    pyautogui.press("volumemute")
    return "Toggled mute bestie! 🔇"

def get_time() -> str:
    """Get current time"""
    now = datetime.datetime.now().strftime("%I:%M %p")
    return f"It is {now} Kriti!"

def get_date() -> str:
    """Get current date"""
    today = datetime.datetime.now().strftime("%B %d, %Y")
    return f"Today is {today} bestie!"