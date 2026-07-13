"""
Basic Weather App
Oasis Infobyte SIP - Python Programming Track - Task 4 (Beginner Tier)

Author: Abhinav Raj

This program fetches and displays real-time weather data for a
user-specified city using the OpenWeatherMap API.
"""

import requests


API_KEY = "ef84f0306804e1596d062ae9e16ed4ce" #important 

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_city_name():
    """Prompts the user for a city name and validates it isn't empty."""
    while True:
        city = input("Enter a city name: ").strip()
        if city:
            return city
        print("Error: City name cannot be empty. Please try again.\n")


def fetch_weather(city, api_key):
    """
    Calls the OpenWeatherMap API for the given city and returns the
    parsed JSON response. Handles network and API errors gracefully.
    """
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"  # Celsius
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
    except requests.exceptions.Timeout:
        print("\nError: The request timed out. Please check your internet connection.")
        return None
    except requests.exceptions.ConnectionError:
        print("\nError: Could not connect. Please check your internet connection.")
        return None

    if response.status_code == 401:
        print("\nError: Invalid API key. Please check your API_KEY value.")
        return None
    elif response.status_code == 404:
        print(f"\nError: City '{city}' not found. Please check the spelling.")
        return None
    elif response.status_code != 200:
        print(f"\nError: Something went wrong (status code {response.status_code}).")
        return None

    return response.json()


def display_weather(data):
    """Prints the relevant weather details in a readable format."""
    city_name = data["name"]
    country = data["sys"]["country"]
    temp_c = data["main"]["temp"]
    temp_f = (temp_c * 9 / 5) + 32
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"].title()
    wind_speed = data["wind"]["speed"]

    print("\n" + "=" * 40)
    print(f"  Weather in {city_name}, {country}")
    print("=" * 40)
    print(f"  Condition     : {description}")
    print(f"  Temperature   : {temp_c:.1f}°C  ({temp_f:.1f}°F)")
    print(f"  Humidity      : {humidity}%")
    print(f"  Wind Speed    : {wind_speed} m/s")
    print("=" * 40)


def main():
    print("=" * 40)
    print("          BASIC WEATHER APP")
    print("=" * 40)

    if API_KEY == "PASTE_YOUR_OPENWEATHERMAP_API_KEY_HERE":
        print("\nError: You haven't added your API key yet.")
        print("Open this file and replace API_KEY with your own key")
        print("from https://openweathermap.org/\n")
        return

    while True:
        city = get_city_name()
        weather_data = fetch_weather(city, API_KEY)

        if weather_data:
            display_weather(weather_data)

        again = input("\nCheck weather for another city? (y/n): ").strip().lower()
        if again != "y":
            print("\nThank you for using the Basic Weather App. Stay safe!")
            break
        print()


if __name__ == "__main__":
    main() 