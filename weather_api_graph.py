import requests
import pandas as pd
import matplotlib.pyplot as plt

API_KEY = "demo"   # We will replace later if needed
CITY = "Mumbai"

url = f"https://api.open-meteo.com/v1/forecast?latitude=19.07&longitude=72.87&hourly=temperature_2m"

response = requests.get(url)
data = response.json()

temps = data["hourly"]["temperature_2m"][:24]
hours = list(range(24))

df = pd.DataFrame({
    "Hour": hours,
    "Temperature": temps
})

print(df.head())

plt.plot(df["Hour"], df["Temperature"])
plt.xlabel("Hour")
plt.ylabel("Temperature")
plt.title("Temperature Forecast - Mumbai")
plt.show()