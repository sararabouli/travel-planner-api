import httpx
from app.config import settings


def main():
    city = "Paris"
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": settings.openweather_api_key,
        "units": "metric",
        "lang": "fr",
    }

    response = httpx.get(url, params=params, timeout=10)
    print("Status code:", response.status_code)
    data = response.json()
    print(data)

    if response.status_code == 200:
        print("Température :", data["main"]["temp"])
        print("Conditions :", data["weather"][0]["description"])


if __name__ == "__main__":
    main()