import pytest
import allure
from helpers.register_courier import register_new_courier_and_return_login_password, login_courier, delete_courier

@pytest.fixture
def courier():
    with allure.step("Создание нового курьера и получение ID"):
        login, password, first_name = register_new_courier_and_return_login_password()
        courier_id = login_courier(login, password)

    data = {
        "login": login,
        "password": password,
        "first_name": first_name,
        "id": courier_id
    }

    yield data

    with allure.step("Удаление курьера после теста"):
        delete_courier(courier_id)
