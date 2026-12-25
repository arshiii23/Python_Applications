import os
import tkinter as tk
import requests

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather():
    city = city_entry.get().strip()

    if not city:
        result_label.config(text="Enter a city name")
        return
    if not API_KEY:
        result_label.config(text="API key not set")
        return

    try:
        response = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": city, "appid": API_KEY, "units": "metric"},
            timeout=10,
        )
    except requests.RequestException:
        result_label.config(text="Could not connect. Check your internet.")
        return

    if response.status_code == 200:
        data = response.json()
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        result_label.config(text=f"Temperature: {temp}°C\nWeather: {weather}")
    elif response.status_code == 404:
        result_label.config(text="City not found")
    elif response.status_code == 401:
        result_label.config(text="Invalid API key")
    else:
        result_label.config(text="Weather service error. Try again later.")

# GUI
root = tk.Tk()
root.title("Weather Dashboard")

city_entry = tk.Entry(root)
city_entry.pack()

button = tk.Button(root, text="Get Weather", command=get_weather)
button.pack()

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
