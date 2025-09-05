import requests
from app.core.config import OPENWEATHER_API_KEY


def get_weather_by_city(city: str, units: str = "metric") -> str:
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": OPENWEATHER_API_KEY, "units": units}
    try:
        r = requests.get(url, params=params, timeout=15)
        if r.status_code == 401:
            return "API key error: Please check your OpenWeather API key"
        elif r.status_code == 404:
            return f"City '{city}' not found. Please check the spelling."
        elif r.status_code != 200:
            return f"API error: Status {r.status_code}"
        data = r.json()
    except requests.exceptions.Timeout:
        return "Request timed out. Please try again."
    except requests.exceptions.ConnectionError:
        return "Connection error. Please check your internet connection."
    except Exception as e:
        return f"Error fetching weather: {str(e)}"

    main = data.get("weather", [{}])[0].get("description", "").capitalize()
    temp = data.get("main", {}).get("temp")
    feels = data.get("main", {}).get("feels_like")
    humidity = data.get("main", {}).get("humidity")

    parts = [f"Weather in {city}: {main}."]
    if temp is not None:
        parts.append(f"Temperature {int(round(temp))} degrees.")
    if feels is not None:
        parts.append(f"Feels like {int(round(feels))}.")
    if humidity is not None:
        parts.append(f"Humidity {int(round(humidity))} percent.")
    return " ".join(parts)


