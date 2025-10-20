# Takes the raw json file and cleans it into a clean tabular csv file

print(">>> Running clean_weather.py file")
import sys
print(">>> Python version:", sys.version)

import json                     # For handling JSON data
import pandas as pd             # For data manipulation and analysis
import os
import shutil                  # For file operations like copying files

def clean_data(raw_weather_file):
    with open(raw_weather_file, "r") as f:
        data = json.load(f)               # Load raw JSON data

    # Convert hourly json arrays into a structured table ( DataFrame)

    hourly_data_df =  pd.DataFrame({
        "timestamp": data["hourly"]["time"],
        "temperature": data["hourly"]["temperature_2m"],
        "humidity": data["hourly"]["relative_humidity_2m"]
                })

    # Convert timestamp strings to datetime objects for easier analysis

    hourly_data_df["timestamp"] = pd.to_datetime(hourly_data_df["timestamp"])

    # Drop any rows where temperature and humidity are missing

    hourly_data_df.dropna(inplace=True)

    #Create new file name for cleaned data

    cleaned_path = raw_weather_file.replace("raw_","cleaned_").replace(".json",".csv") # naming keeps raw and clean data in same folder

    # Save the cleaned DataFrame to a CSV file

    hourly_data_df.to_csv(cleaned_path, index=False) # Index false to avoid writing row numbers

    print(f">>> Cleaned weather data saved to {cleaned_path}")
    return cleaned_path

def save_to_dest(cleaned_path):
    # dest path
    dest_path = os.path.expanduser(f"~/airflow_projects/destination")
    os.makedirs(dest_path, exist_ok=True) # Create destination folder if it doesn't exist

    shutil.copy(cleaned_path, dest_path) # Copy cleaned file to destination folder
    print(f">>> Cleaned file copied to destination folder: {dest_path}")
    return dest_path

if __name__ == "__main__":
    # For testing the script independently
    test_raw_file = os.path.expanduser(f"~/airflow_projects/output/raw_weather_20251016_2216.json") # Example raw file path
    print("Cleaning data...")
    cleaned_file = clean_data(test_raw_file)
    print("Data cleaned.")
    print("Saving cleaned data to destination...")
    save_to_dest(cleaned_file)
    print("Cleaned data saved to destination.")