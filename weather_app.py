import tkinter as tk
from tkinter import messagebox
import requests

# --- CONFIGURE YOUR API KEY HERE ---
API_KEY = "44affbeb54fd171cefc60a3a085d24ff"  # ← REPLACE THIS WITH YOUR REAL KEY!
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

# Function to fetch weather data
def get_weather(city):
    try:
        url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            return None, data["message"]

        # Extract relevant info
        weather = {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temp": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "description": data["weather"][0]["description"].title(),
            "icon": data["weather"][0]["icon"]
        }
        return weather, None

    except Exception as e:
        return None, str(e)

# Function to update UI with weather data
def show_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name!")
        return

    weather, error = get_weather(city)
    if error:
        messagebox.showerror("Error", error)
        return

    # Update labels
    city_label.config(text=f"{weather['city']}, {weather['country']}")
    temp_label.config(text=f"Temperature: {weather['temp']}°C")
    feels_like_label.config(text=f"Feels Like: {weather['feels_like']}°C")
    humidity_label.config(text=f"Humidity: {weather['humidity']}%")
    desc_label.config(text=f"Condition: {weather['description']}")

# --- GUI SETUP ---
root = tk.Tk()
root.title("🌤️ Weather App")
root.geometry("400x350")
root.configure(bg="#f0f8ff")

# Title
title_label = tk.Label(root, text="🌍 Weather App", font=("Arial", 18, "bold"), bg="#f0f8ff", fg="#0055aa")
title_label.pack(pady=10)

# City input
city_frame = tk.Frame(root, bg="#f0f8ff")
city_frame.pack(pady=10)

city_label_input = tk.Label(city_frame, text="Enter City:", font=("Arial", 12), bg="#f0f8ff")
city_label_input.pack(side=tk.LEFT)

city_entry = tk.Entry(city_frame, font=("Arial", 12), width=20)
city_entry.pack(side=tk.LEFT, padx=5)

search_button = tk.Button(city_frame, text="🔍 Search", font=("Arial", 12), command=show_weather, bg="#007bff", fg="white")
search_button.pack(side=tk.LEFT)

# Weather display area
result_frame = tk.Frame(root, bg="#f0f8ff", padx=20, pady=10)
result_frame.pack(pady=10, fill="both", expand=True)

city_label = tk.Label(result_frame, text="", font=("Arial", 16, "bold"), bg="#f0f8ff", fg="#333")
city_label.pack(pady=5)

temp_label = tk.Label(result_frame, text="", font=("Arial", 14), bg="#f0f8ff", fg="#0055aa")
temp_label.pack(pady=2)

feels_like_label = tk.Label(result_frame, text="", font=("Arial", 14), bg="#f0f8ff", fg="#0055aa")
feels_like_label.pack(pady=2)

humidity_label = tk.Label(result_frame, text="", font=("Arial", 14), bg="#f0f8ff", fg="#0055aa")
humidity_label.pack(pady=2)

desc_label = tk.Label(result_frame, text="", font=("Arial", 14), bg="#f0f8ff", fg="#0055aa")
desc_label.pack(pady=2)

# Start the app
root.mainloop()