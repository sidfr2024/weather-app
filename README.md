# weather-app
A simple Python console-based Weather App that fetches real-time temperature, humidity, and weather conditions using the OpenWeatherMap API. Perfect for beginners learning APIs, JSON, and the requests module.
Weather App (Console) – Python

This project is a beginner-friendly Python console application that shows real-time weather information for any city in the world.
It uses the OpenWeatherMap API to fetch:

🌡️ Temperature (°C)

☁️ Weather condition

💧 Humidity

The app demonstrates how to work with APIs, HTTP requests, and JSON data in Python.

📌 Features

✔ Fetches real-time weather data
✔ Displays temperature, humidity & condition
✔ Uses OpenWeatherMap API
✔ Simple and easy to understand
✔ Works for any city worldwide

🧾 Project Description

This program asks the user to enter a city name. It then sends a request to the OpenWeatherMap server using the requests library. The API returns weather information in JSON format, which the program extracts and displays.
This is a great beginner project for learning about:

How APIs work

Making HTTP GET requests

Reading and understanding JSON

Accessing dictionary data in Python

🛠️ Technologies Used

Python

Requests library

JSON (API response)

📥 Installation & Setup
1. Install Python

Ensure Python is installed:

python --version

2. Install Dependencies
pip install requests

3. Get an API Key

Go to: https://openweathermap.org/

Create an account → API Keys → Copy your key.

▶️ How to Run the Program

Replace "YOUR_API_KEY_HERE" with your actual OpenWeatherMap API key.

Run the script:

python weather_app.py


Enter your city name when asked.

View your weather report!

📄 Example Code
import requests

def get_weather(city, api_key):
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(base_url, params=params)

    if response.status_code == 200:
        data = response.json()

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]

        print(f"\nWeather in {city}:")
        print(f"Temperature: {temperature}°C")
        print(f"Condition: {condition.capitalize()}")
        print(f"Humidity: {humidity}%")
    else:
        print("\nCity not found! Please enter a valid city name.")

api_key = "YOUR_API_KEY_HERE"

city = input("Enter your city name: ")
get_weather(city, api_key)

🚀 Future Enhancements

Add wind speed

Add “feels like” temperature

Add sunrise/sunset times

Add error handling

Create a GUI version

Allow multiple lookups in a loop

📄 License

This project is open-source and free to use.
