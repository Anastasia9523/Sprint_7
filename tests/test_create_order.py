import allure
import pytest
import requests
from data import ORDERS_URL

@allure.epic("Orders API")
@allure.feature("Create order")
class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цветов самоката")
    @pytest.mark.parametrize("colors", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order(self, colors):
        with allure.step(f"Готовим тело запроса с цветами: {colors}"):
            payload = {
                "firstName": "Бонни",
                "lastName": "Паркер",
                "address": "Москва",
                "metroStation": 4,
                "phone": "+79999999999",
                "rentTime": 5,
                "deliveryDate": "2025-11-21",
                "comment": "Тест заказа",
                "color": colors
            }

        with allure.step("Отправляем POST запрос на создание заказа"):
            response = requests.post(ORDERS_URL, json=payload)

        with allure.step("Проверяем статус-код"):
            assert response.status_code == 201

        with allure.step("Проверяем, что ответ содержит track"):
            assert "track" in response.json()
