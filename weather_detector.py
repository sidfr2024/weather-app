import requests

def get_weather(city,api_key):
    base_url="https://api.openweathermap.org/data/2.5/weather"
    params={
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response=requests.get(base_url,params=params)

    if response.status_code==200:
        data=response.json()

        temperature=data["main"]["temp"]
        humidity=data["main"]["humidity"]
        condition=data["weather"][0]["description"]

        print(f"\nWeather in {city}:")
        print(f"Temperature: {temperature}°C")
        print(f"Condition: {condition.capitalize()}")
        print(f"Humidity: {humidity}%")
    else:
        print("\nCity not found! Please enter a valid city name.")

api_key="a2b2e5580d8d24ec113662782ff427ad"

city=input("Enter your city name:")
get_weather(city,api_key)


