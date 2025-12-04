import datetime as dt

import requests

from config import API_KEY

_GEO_URL = "http://api.openweathermap.org/geo/1.0/direct"
_ONECALL_URL = "https://api.openweathermap.org/data/3.0/onecall"


def _get_coordinates(location: str) -> tuple[float, float, str, str]:
    """Convert a location string to lat/lon, exact name, and country code."""
    resp = requests.get(
        _GEO_URL,
        params={"q": location, "limit": 1, "appid": API_KEY},
        timeout=10,
    )
    resp.raise_for_status()
    data = resp.json()
    if not data:
        raise ValueError("Location not found")
    entry = data[0]
    return entry["lat"], entry["lon"], entry["name"], entry.get("country", "")


def get_7day_forecast(location: str) -> dict:
    """Return a dict with location name, country, and a 7‑day forecast (day, night, humidity)."""
    lat, lon, name, country = _get_coordinates(location)

    resp = requests.get(
        _ONECALL_URL,
        params={
            "lat": lat,
            "lon": lon,
            "exclude": "current,minutely,hourly,alerts",
            "units": "metric",
            "appid": API_KEY,
        },
        timeout=10,
    )
    resp.raise_for_status()
    raw = resp.json()

    forecast = []
    for day in raw["daily"][:7]:
        forecast.append(
            {
                "date": dt.datetime.fromtimestamp(day["dt"]).strftime("%Y-%m-%d"),
                "day_temp": day["temp"]["day"],
                "night_temp": day["temp"]["night"],
                "humidity": day["humidity"],
            }
        )

    return {"location": name, "country": country, "forecast": forecast}
