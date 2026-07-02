"""
YouTube automation — search and play videos.
"""

import webbrowser
import urllib.parse

def play_youtube(query: str) -> str:
    """Search and open YouTube video"""
    encoded = urllib.parse.quote(query)
    url = f"https://www.youtube.com/results?search_query={encoded}"
    webbrowser.open(url)
    return f"Playing {query} on YouTube Kriti!"

def open_youtube() -> str:
    """Open YouTube homepage"""
    webbrowser.open("https://www.youtube.com")
    return "Opening YouTube bestie!"