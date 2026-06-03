import requests
 
def weather_data(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=fc8e03f0fed905b6415e95c302ebe553&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        print(data['main']['temp'])
    except requests.exceptions.RequestException as e:
      print(e)

city = input("Enter city name:")
weather_data(city)