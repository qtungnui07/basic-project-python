
import requests
API_KEY = "ff0c02c8365f68abc70c25e58cae97a7"
city = "Hanoi"

url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=vi"

response = requests.get(url)
data = response.json()

if response.status_code == 200:
    temp = data["main"]["temp"]
    weather = data["weather"][0]["description"]
    humidity = data["main"]["humidity"]
    wind = data["wind"]["speed"]

    print(f"🌍 Thời tiết tại {city}:")
    print(f"🌡️ Nhiệt độ: {temp}°C")
    print(f"☁️ Trạng thái: {weather}")
    print(f"💧 Độ ẩm: {humidity}%")
    print(f"💨 Gió: {wind} m/s")
else:
    print("❌ Lỗi lấy dữ liệu:", data.get("message"))
