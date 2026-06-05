import httpx

from app.config import settings


OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_current_weather(city: str) -> dict:
    params = {
        "q": city,
        "appid": settings.openweather_api_key,
        "units": "metric",
        "lang": "fr",
    }

    response = httpx.get(
        OPENWEATHER_URL,
        params=params,
        timeout=10,
    )

    if response.status_code == 404:
        return {
            "error": "CITY_NOT_FOUND",
            "message": "La ville demandée est introuvable.",
        }

    if response.status_code != 200:
        return {
            "error": "WEATHER_API_UNAVAILABLE",
            "message": "Le service météo est momentanément indisponible.",
        }

    data = response.json()

    return {
        "temperature": data["main"]["temp"],
        "conditions": data["weather"][0]["description"],
    }