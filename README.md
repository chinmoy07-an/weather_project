# 🌤️ Weather Data Pipeline (Python + PostgreSQL)

This project fetches real-time weather data using the **Open-Meteo API**, cleans it with **pandas**, saves it locally as a CSV, and loads it into a **PostgreSQL** database — all using standalone Python scripts (no Airflow).

---

## 🚀 How It Works

### 1️⃣ **Fetch Weather Data**
`fetch_weather.py` calls the [Open-Meteo API](https://open-meteo.com/) and fetches temperature and humidity data for a specific location.

### 2️⃣ **Clean Data**
`clean_weather.py` cleans missing values, standardizes columns, and formats timestamps & writes the cleaned data into a local CSV file.

### 3️⃣  **Load to PostgreSQL**
`load_postgres.py` connects to your local Postgres DB and inserts the CSV data into a table.

### 🚀 **Install Dependencies**

`pip install -r requirements.txt`

### 🧪 Verify Data in PostgreSQL

Once data is loaded:
`psql -h localhost -U username -d db_name`

Then run:
`SELECT * FROM <table_name> LIMIT 10;`