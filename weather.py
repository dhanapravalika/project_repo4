class WeatherData:
    def __init__(self, city):
        self.city = city
        self.data = {
            "Hyderabad": {"temp": 29, "feels_like": 31, "weather": "Clear Sky", "humidity": 42, "wind": 3.6},
            "Chennai": {"temp": 32, "feels_like": 35, "weather": "Humid", "humidity": 70, "wind": 4.5},
            "Delhi": {"temp": 25, "feels_like": 27, "weather": "Hazy", "humidity": 50, "wind": 2.8},
            "Mumbai": {"temp": 30, "feels_like": 33, "weather": "Cloudy", "humidity": 65, "wind": 3.2},
        }
    def fetch_weather(self):
        if self.city in self.data:
            info = self.data[self.city]
            print(f"\n🌤 Weather Details for {self.city} 🌤")
            print(f"Temperature: {info['temp']}°C")
            print(f"Feels Like: {info['feels_like']}°C")
            print(f"Weather: {info['weather']}")
            print(f"Humidity: {info['humidity']}%")
            print(f"Wind Speed: {info['wind']} m/s")
        else:
            print("City not found in our database.")
city_name = input("Enter city name: ").title()
weather = WeatherData(city_name)
weather.fetch_weather()

