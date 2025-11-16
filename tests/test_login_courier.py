import allure
import requests
from data import LOGIN_URL
from helpers.register_courier import generate_random_string


@allure.epic("Courier API") 
@allure.feature("Login courier")
class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_login_success(self, courier):
        with allure.step("Отправка запроса на логин"):
            response = requests.post(LOGIN_URL, data={
                "login": courier["login"],
                "password": courier["password"]
            })

        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            assert "id" in response.json()

    @allure.title("Ошибка при авторизации с неверным паролем")
    def test_login_wrong_password(self, courier):
        with allure.step("Попытка логина с неправильным паролем"):
            response = requests.post(LOGIN_URL, data={
                "login": courier["login"],
                "password": "wrongpass"
            })

        with allure.step("Проверка ответа"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка при отсутствии обязательного поля password")
    def test_login_without_required_field(self):
        with allure.step("Попытка логина без пароля"):
            response = requests.post(LOGIN_URL, data={"login": "test_login"})

        with allure.step("Проверка ответа"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Ошибка при авторизации несуществующего пользователя")
    def test_login_nonexistent_user(self):
        from helpers.register_courier import generate_random_string
        fake_login = generate_random_string()
        fake_password = generate_random_string()

        with allure.step("Попытка логина несуществующим пользователем"):
            response = requests.post(LOGIN_URL, data={"login": fake_login, "password": fake_password})

        with allure.step("Проверка ответа"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"
