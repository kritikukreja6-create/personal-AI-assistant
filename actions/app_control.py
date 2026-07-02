import subprocess
import os
import webbrowser
from utils.app_paths import APP_PATHS

# Known websites as fallback
WEBSITE_FALLBACKS = {
    "instagram": "https://www.instagram.com",
    "gmail": "https://mail.google.com",
    "google drive": "https://drive.google.com",
    "pinterest": "https://www.pinterest.com",
    "github": "https://www.github.com",
    "stackoverflow": "https://stackoverflow.com",
    "twitter": "https://www.twitter.com",
    "facebook": "https://www.facebook.com",
    "linkedin": "https://www.linkedin.com",
    "reddit": "https://www.reddit.com",
    "youtube": "https://www.youtube.com",
    "netflix": "https://www.netflix.com",
    "amazon": "https://www.amazon.in",
    "whatsapp web": "https://web.whatsapp.com",
}

def open_app(app_name: str) -> str:
    """
    Opens an app by name.
    Priority: APP_PATHS → Website fallback → Windows search
    """
    app_name = app_name.lower().strip()

    # 1. Check APP_PATHS dictionary first
    for key, path in APP_PATHS.items():
        if key in app_name or app_name in key:
            try:
                if path.startswith("start "):
                    os.system(path)
                elif path in ["notepad", "calc", "mspaint",
                              "taskmgr", "explorer",
                              "snippingtool", "code"]:
                    subprocess.Popen(path)
                else:
                    subprocess.Popen(path)
                return f"Opening {key} for you Kriti!"
            except Exception as e:
                print(f"App error: {e}")

    # 2. Check website fallbacks
    for key, url in WEBSITE_FALLBACKS.items():
        if key in app_name or app_name in key:
            webbrowser.open(url)
            return f"Opening {key} in your browser Kriti!"

    # 3. Last resort — Windows tries to find it
    os.system(f"start {app_name}")
    return f"Trying to open {app_name} bestie!"

def list_apps() -> str:
    """Returns list of known apps"""
    apps = list(APP_PATHS.keys())
    return "I can open: " + ", ".join(apps)