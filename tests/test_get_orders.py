import allure
import requests
from data import ORDERS_URL

@allure.epic("Orders API")
@allure.feature("Get orders list")
class TestGetOrdersList:

    @allure.title("Получение списка заказов")
    def test_get_orders_list(self):
        with allure.step("Отправляем GET запрос на получение списка заказов"):
             response = requests.get(ORDERS_URL)

        with allure.step("Проверяем статус-код"):
            assert response.status_code == 200

        with allure.step("Проверяем, что в ответе есть ключ 'orders'"):
            assert "orders" in response.json()

        with allure.step("Проверяем, что 'orders' — это список"):
            assert isinstance(response.json()["orders"], list)
