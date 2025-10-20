print(">>> Running fetch_weather.py file")
import sys
print(">>> Python version:", sys.version)


import requests                 # For making HTTP requests to APIs
import json                     # For handling JSON data
from datetime import datetime   # To get current date and file
import os                       # For file path operations

def fetch_weather_data():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 12.9719,  # Bengaluru
        "longitude": 77.5937,
        "hourly": "temperature_2m,relative_humidity_2m", # Request hourly data for temperature 2 m above ground  and humidity at 2 m
    }

    response = requests.get(url, params=params) # Send GET request to the API
    response.raise_for_status()                 #Check if returned any HTTP error
    data = response.json()                      # Convert JSON response into Python dictionary

    print("Saving data to file...")

    filename = os.path.expanduser(f"~/airflow_projects/output/raw_weather_{datetime.now().strftime('%Y%m%d_%H%M')}.json")
    os.makedirs(os.path.dirname(filename), exist_ok=True) # Creates folder if it doesn't exist
    with open(filename, "w") as f:
        json.dump(data, f)
    return filename

if __name__ == "__main__":
    print("Fetching weather data...")
    fetch_weather_data() # just for testing the script independently
    print("Weather data fetched and saved.")
    #Once data is fetched we will write another py to clean the data
