from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime
import requests

if __name__ == '__main__':
    print(f"Текущая дата: {datetime.now().date()}")
    calculate_salary()
    get_employees()


def fetch_posts():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("Успешный запрос! Данные:")
        print(f"Заголовок: {data['title']}")
        print(f"Текст: {data['body']}")
    else:
        print(f"Ошибка запроса: {response.status_code}")


if __name__ == "__main__":
    fetch_posts()