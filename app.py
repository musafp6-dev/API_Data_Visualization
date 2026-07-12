import requests
import pandas as pd

# Apni API key yaha paste karo
API_KEY = "139fced8c5ecaa24f8e7ad82309d3ce7"

# City Name
CITY = "Pune"

# API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

# API Request
response = requests.get(url)

# JSON Data
data = response.json()

# Check API Response
if response.status_code == 200:

    weather = {
        "City": CITY,
        "Temperature (°C)": data["main"]["temp"],
        "Feels Like (°C)": data["main"]["feels_like"],
        "Humidity (%)": data["main"]["humidity"],
        "Pressure (hPa)": data["main"]["pressure"],
        "Wind Speed (m/s)": data["wind"]["speed"]
    }

    df = pd.DataFrame([weather])

    print(df)

    df.to_csv("data.csv", index=False)

    print("Data Saved Successfully!")

    import matplotlib.pyplot as plt
    import seaborn as sns

    # Graph Style
    sns.set_style("whitegrid")

    # Data for plotting
    labels = ["Temperature", "Feels Like", "Humidity", "Pressure", "Wind Speed"]
    values = [
        weather["Temperature (°C)"],
        weather["Feels Like (°C)"],
        weather["Humidity (%)"],
        weather["Pressure (hPa)"] / 10,   # Pressure ko scale kiya hai
        weather["Wind Speed (m/s)"] * 10  # Wind ko scale kiya hai
    ]

    # Create Figure
    plt.figure(figsize=(10,6))
    
    # Bar Plot
    sns.barplot(x=labels, y=values)

    plt.title(f"Weather Dashboard - {CITY}")
    plt.xlabel("Weather Parameters")
    plt.ylabel("Values")

    # Save Image
    plt.savefig("weather_dashboard.png")

    # Show Graph
    plt.show()

    print("Dashboard Saved Successfully!")

else:
    print("Error:", data)
