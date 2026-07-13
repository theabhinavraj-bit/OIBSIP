# Basic Weather App

**Oasis Infobyte SIP — Python Programming Track — Task 4 (Beginner Tier)**

## Objective
A Python command-line application that fetches and displays real-time
weather data for a user-specified city using the OpenWeatherMap API.

## Tech Stack
- Python 3
- `requests` library
- OpenWeatherMap API (free tier)

## Features
- Prompts the user to enter a city name
- Makes an API call to OpenWeatherMap and parses the JSON response
- Displays: current temperature (°C and °F), humidity percentage,
  weather condition description, and wind speed
- Handles errors gracefully: city not found, invalid API key,
  network timeout, connection errors
- Input validation: rejects empty city names
- Option to check weather for another city without restarting

## Setup Instructions

### 1. Install the required library