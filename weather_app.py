import requests

def get_weather(city):
    # ВСТАВЬТЕ СЮДА ВАШ КЛЮЧ (то что скопировали с сайта)
    API_KEY = "e4470bf37c4941c6822b15ebfbb51d1f"  # Например: "a1b2c3d4e5f6g7h8i9j0"
    
    # Создаем URL для запроса
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ru"
    
    try:
        # Делаем запрос к API (таймаут 5 секунд)
        response = requests.get(url, timeout=5)
        
        # Если ключ неверный (401)
        if response.status_code == 401:
            print("ОШИБКА: Неверный API ключ!")
            return None
        
        # Если город не найден (404)
        if response.status_code == 404:
            print(f"ОШИБКА: Город '{city}' не найден!")
            return None
        
        # Если всё хорошо (200)
        if response.status_code == 200:
            # Преобразуем ответ в словарь
            data = response.json()
            
            # Забираем нужные данные
            result = {
                'город': data['name'],
                'температура': data['main']['temp'],
                'описание': data['weather'][0]['description'],
                'влажность': data['main']['humidity'],
                'ветер': data['wind']['speed']
            }
            return result
    
    # Если сервер не отвечает 5 секунд
    except requests.exceptions.Timeout:
        print("ОШИБКА: Таймаут 5 секунд - сервер не отвечает")
        return None
    
    # Другие ошибки
    except Exception as e:
        print(f"ОШИБКА: {e}")
        return None

# ГЛАВНАЯ ЧАСТЬ ПРОГРАММЫ
if __name__ == '__main__':
    # Спрашиваем город
    city_name = input("Введите название города: ")
    
    # Получаем погоду
    weather_data = get_weather(city_name)
    
    # Выводим результат
    if weather_data:
        print("\n" + "="*30)
        print(f"Город: {weather_data['город']}")
        print(f"Температура: {weather_data['температура']}°C")
        print(f"Описание: {weather_data['описание']}")
        print(f"Влажность: {weather_data['влажность']}%")
        print(f"Скорость ветра: {weather_data['ветер']} м/с")
        print("="*30)
    else:
        print("Не удалось получить погоду")