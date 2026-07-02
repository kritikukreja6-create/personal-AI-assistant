"""
All app paths stored in one dictionary.
Add or remove apps here without touching other code.
"""

import os

USER = os.path.expanduser("~")

APP_PATHS = {
    # Browsers
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "firefox": r"C:\Program Files\Mozilla Firefox\firefox.exe",
    "edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",

    # Communication
    "discord": f"{USER}\\AppData\\Local\\Discord\\Update.exe",
    "telegram": f"{USER}\\AppData\\Roaming\\Telegram Desktop\\Telegram.exe",
    "zoom": f"{USER}\\AppData\\Roaming\\Zoom\\bin\\Zoom.exe",
    "skype": "start skype",

    # Dev Tools
    "vs code": "code",
    "vscode": "code",
    "pycharm": r"C:\Program Files\JetBrains\PyCharm 2025.1\bin\pycharm64.exe",
    "github desktop": f"{USER}\\AppData\\Local\\GitHubDesktop\\GitHubDesktop.exe",
    "cursor": f"{USER}\\AppData\\Local\\Programs\\cursor\\Cursor.exe",

    # Media
    "spotify": "start spotify",
    "vlc": r"C:\Program Files\VideoLAN\VLC\vlc.exe",
    "filmora": r"C:\Program Files\Wondershare\Filmora12\Filmora.exe",

    # Microsoft Store Apps (use start protocol)
    "netflix": "start netflix:",
    "prime video": "start primevideo://",
    "whatsapp": "start whatsapp",
    "chatgpt": "start chatgpt",
    "xbox": "start xbox",

    # Windows Built-in
    "notepad": "notepad",
    "calculator": "calc",
    "paint": "mspaint",
    "task manager": "taskmgr",
    "file explorer": "explorer",
    "snipping tool": "snippingtool",
    "settings": "start ms-settings:",
    "sticky notes": "start ms-stickynotes:",
    "todo": "start ms-todo://",
    "microsoft to do": "start ms-todo://",
    "media player": "start ms-windows-store://pdp/?ProductId=9WZDNCRFHVJL",

    # Other
    "steam": r"C:\Program Files (x86)\Steam\steam.exe",
    "dropbox": f"{USER}\\AppData\\Local\\Dropbox\\Dropbox.exe",
    "anydesk": r"C:\Program Files (x86)\AnyDesk\AnyDesk.exe",
    "obs": r"C:\Program Files\obs-studio\bin\64bit\obs64.exe",
    # Add these inside APP_PATHS dictionary
    "whatsapp": "start whatsapp:",
    "discord": r"C:\Users\kriti\AppData\Local\Discord\app-1.0.9231\Discord.exe",
    "netflix": "start netflix:",  
}