"""
Web search and browser automation.
"""

import webbrowser

def search_google(query: str) -> str:
    """Search Google"""
    url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    webbrowser.open(url)
    return f"Searching Google for {query} bestie!"

def open_website(url: str) -> str:
    """Open any website"""
    if not url.startswith("http"):
        url = "https://" + url
    webbrowser.open(url)
    return f"Opening {url} Kriti!"

def search_weather(city: str = "") -> str:
    """Search weather"""
    query = f"weather in {city}" if city else "weather today"
    webbrowser.open(
        f"https://www.google.com/search?q={query.replace(' ', '+')}"
    )
    return f"Checking weather{' in ' + city if city else ''} bestie!"

def search_news() -> str:
    """Open Google News"""
    webbrowser.open("https://news.google.com")
    return "Opening latest news for you Kriti!"

WEBSITES = {
    "youtube": "https://www.youtube.com",
    "instagram": "https://www.instagram.com",
    "gmail": "https://mail.google.com",
    "google drive": "https://drive.google.com",
    "twitter": "https://www.twitter.com",
    "pinterest": "https://www.pinterest.com",
    "github": "https://www.github.com",
    "stackoverflow": "https://stackoverflow.com",
    "chatgpt": "https://chat.openai.com",
    "facebook": "https://www.facebook.com",
    "linkedin": "https://www.linkedin.com",
    "reddit": "https://www.reddit.com",
    "netflix": "https://www.netflix.com",
    "amazon": "https://www.amazon.in",
    "flipkart": "https://www.flipkart.com",
    "whatsapp": "https://web.whatsapp.com",
    "telegram": "https://web.telegram.org",
    "zoom": "https://zoom.us",
    "spotify": "https://open.spotify.com",
    "prime video": "https://www.primevideo.com",
}

def open_known_website(name: str) -> str:
    """Open a known website by name"""
    name = name.lower().strip()
    for key, url in WEBSITES.items():
        if key in name or name in key:
            webbrowser.open(url)
            return f"Opening {key} Kriti!"
    return search_google(name)