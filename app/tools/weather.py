"""Weather tool using Open-Meteo API (free, no key required)."""

import requests

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_weather(city: str) -> str:
    """Get current weather for a city.

    Args:
        city: City name (Arabic or English).

    Returns:
        Weather description string.
    """
    try:
        geo = requests.get(
            GEOCODE_URL, params={"name": city, "count": 1}, timeout=10
        ).json()

        if not geo.get("results"):
            return f"Could not find location: {city}"

        loc = geo["results"][0]
        lat, lon = loc["latitude"], loc["longitude"]
        name = loc.get("name", city)

        weather = requests.get(
            WEATHER_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "current_weather": True,
            },
            timeout=10,
        ).json()

        cw = weather["current_weather"]
        return (
            f"Weather in {name}: {cw['temperature']}°C, "
            f"wind {cw['windspeed']} km/h, "
            f"WMO code {cw['weathercode']}"
        )
    except Exception as e:
        return f"Weather error: {e}"
