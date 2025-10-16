import json

import requests


print("=== Практическая работа 12: GitHub API в Python ===")

print("\n=== Вариант 6: Статистика активности (последняя цифра в зачетке) ===")

username6 = input("Введите имя пользователя GitHub: ")

try:
    response6 = requests.get(f"https://api.github.com/users/{username6}")
    if response6.status_code == 200:
        user_data6 = response6.json()
        
        print(f"\nСтатистика активности пользователя {username6}:")
        print(f"Публичные репозитории: {user_data6.get('public_repos')}")
        print(f"Приватные репозитории: {user_data6.get('total_private_repos', 'Недоступно')}")
        print(f"Подписчики: {user_data6.get('followers')}")
        print(f"Подписки: {user_data6.get('following')}")
        print(f"Дата регистрации: {user_data6.get('created_at')}")
        print(f"Последняя активность: {user_data6.get('updated_at')}")
    else:
        print(f"Пользователь {username6} не найден")
except requests.RequestException as e:
    print(f"Ошибка при запросе: {e}")

print("\n=== Программа завершена ===")