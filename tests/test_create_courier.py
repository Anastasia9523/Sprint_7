import allure
import requests
from data import COURIER_URL
from helpers.register_courier import generate_random_string

@allure.epic("Courier API")
@allure.feature("Create courier")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        with allure.step("Генерируем данные нового курьера"):
           login = generate_random_string()
           password = generate_random_string()
           first_name = generate_random_string()

           payload = {
               "login": login,
               "password": password,
               "firstName": first_name
           }

        with allure.step("Отправляем запрос на создание курьера"):
           response = requests.post(COURIER_URL, data=payload)

        with allure.step("Проверяем, что курьер успешно создан"):
            assert response.status_code == 201 
            assert response.json().get("ok") is True 

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_same_courier_not_allowed(self):
        with allure.step("Создаём первого курьера"):
            login = generate_random_string()
            password = generate_random_string()
            first_name = generate_random_string()

        with allure.step("Готовим payload для повторного создания того же курьера"):
            payload = {
                "login": login,
                "password": password,
                "firstName": first_name
            }

        requests.post(COURIER_URL, data=payload)

        with allure.step("Пытаемся создать курьера повторно"):
            response = requests.post(COURIER_URL, data=payload)

        with allure.step("Проверяем, что сервер отклонил повторное создание"):
            assert response.status_code == 409
            assert "Этот логин уже используется" in response.json()["message"]

    @allure.title("Создание курьера без обязательного поля password → ошибка 400")
    def test_create_courier_without_required_field(self):
        with allure.step("Готовим payload без обязательного поля password"):
            payload = {
                "login": generate_random_string(),
                "firstName": generate_random_string()
            }

        with allure.step("Отправляем запрос"):
            response = requests.post(COURIER_URL, data=payload)

        with allure.step("Проверяем ошибку 400 и сообщение"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Создание курьера без логина → ошибка 400")
    def test_create_courier_without_login(self):
        with allure.step("Готовим payload без login"):
            payload = {
                "password": generate_random_string(),
                "firstName": generate_random_string()
            }

        with allure.step("Отправляем запрос"):
            response = requests.post(COURIER_URL, data=payload)

        with allure.step("Проверяем ошибку 400 и сообщение"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"
