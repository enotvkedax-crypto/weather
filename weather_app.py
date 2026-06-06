import requests

def get_weather(city):
    API_KEY = "e4470bf37c4941c6822b15ebfbb51d1f" 
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ru"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 401:
            print("Неверный API ключ")
            return None
        if response.status_code == 404:
            print(f"Город '{city}' не найден")
            return None
        if response.status_code == 200:
            data = response.json()
            result = {
                'город': data['name'],
                'температура': data['main']['temp'],
                'описание': data['weather'][0]['description'],
                'влажность': data['main']['humidity'],
                'ветер': data['wind']['speed']
            }
            return result
    except requests.exceptions.Timeout:
        print("Ошиюка: таймаут 5 секунд - сервер не отвечает")
        return None
    except Exception as e:
        print(f"Ошибка: {e}")
        return None

if __name__ == '__main__':
    city_name = input("Введите название города: ")
    weather_data = get_weather(city_name)
    if weather_data:
        print()
        print(f"Город: {weather_data['город']}")
        print(f"Температура: {weather_data['температура']}°C")
        print(f"Описание: {weather_data['описание']}")
        print(f"Влажность: {weather_data['влажность']}%")
        print(f"Скорость ветра: {weather_data['ветер']} м/с")
    else:
        print("Не удалось получить погоду")
