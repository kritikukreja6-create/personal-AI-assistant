"""
External API services — weather, news, Wikipedia.
"""

import os
import requests
import webbrowser

# ---- WIKIPEDIA ----
def get_wikipedia_summary(query: str) -> str:
    """Get a short Wikipedia summary"""
    try:
        import wikipedia
        result = wikipedia.summary(query, sentences=2)
        return result
    except Exception:
        # Fallback to Google search
        webbrowser.open(
            f"https://en.wikipedia.org/wiki/{query.replace(' ', '_')}"
        )
        return f"Opening Wikipedia for {query} Kriti!"

# ---- WEATHER API ----
def get_weather(city: str = "Delhi") -> str:
    """
    Get weather using OpenWeatherMap API.
    Get free key at: https://openweathermap.org/api
    Add WEATHER_API_KEY to your .env file
    """
    api_key = os.getenv("WEATHER_API_KEY")

    if not api_key:
        # Fallback to Google search
        webbrowser.open(
            f"https://www.google.com/search?q=weather+in+{city}"
        )
        return f"Checking weather in {city} on Google bestie!"

    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url, timeout=5)
        data = response.json()

        if response.status_code == 200:
            temp = data["main"]["temp"]
            feels = data["main"]["feels_like"]
            desc = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]
            return (f"In {city} it is {temp}°C, feels like {feels}°C, "
                   f"{desc}, humidity is {humidity}% Kriti!")
        else:
            return f"Couldn't get weather for {city} bestie!"

    except Exception as e:
        return f"Weather service is down bestie! Try again later."