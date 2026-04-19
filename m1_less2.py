# Модуль 1.Грамотная организация работы над проектами
# Урок 2. Изоляция окружения и управление зависимостями (14.04.2026)
import requests
result = requests.get("https://www.google.com")
print(result.text)

#pip freeze > requirements.txt (создание файла с библиотеками)
#pip install -r requirements.txt (установка всех библиотек из файла)