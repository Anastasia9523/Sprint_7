import allure
import requests
import random
import string
from data import COURIER_URL,LOGIN_URL

def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))

def register_new_courier_and_return_login_password():
    with allure.step("Генерируем случайные данные для нового курьера"):
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

    login_pass = []

    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    with allure.step("Отправляем POST запрос на создание курьера"):
        response = requests.post(COURIER_URL, data=payload)

    
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    return login_pass


@allure.step("Логин курьера для получения ID")
def login_courier(login, password):
    response = requests.post(LOGIN_URL, data={"login": login, "password": password})
    assert response.status_code == 200, f"Ошибка логина. Код: {response.status_code}"
    courier_id = response.json().get("id")
    assert courier_id is not None, "ID курьера отсутствует в ответе"
    return courier_id


@allure.step("Удаление курьера")
def delete_courier(courier_id):
    if courier_id:
        requests.delete(f"{COURIER_URL}/{courier_id}")