import requests

API_KEY= '2bf7e3756f0c508f64a942a92233dcb4'
city = input('City Naam Daalo: ')

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

print(f'City: {city} ')
print(f'Temperature: {data['main']['temp']}°C')
print(f'Weather: {data['weather'][0]['description']}')
git init
git add .
git commit -m "Weather CLI app"
git branch -M main
git remote add origin https://github.com/yashin7code/weather-app.git
git push -u origin main
