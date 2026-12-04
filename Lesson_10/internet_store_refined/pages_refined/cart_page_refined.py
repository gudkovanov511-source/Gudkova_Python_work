import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from internet_store_refined.pages_refined.checkout_page_refined import (
    CheckoutPage
)


@allure.epic("Корзина потребителя")
class CartPage:

    CHECKOUT = (By.ID, "checkout")
    CART_ITEMS = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Проверяем наличие товаров в корзине")
    def get_cart_items(self) -> list[str]:
        """
        Метод возвращает список названий товаров, находящихся в корзине

        :return: Список названий товаров (list[str])
        """
        items = self.driver.find_elements(*self.CART_ITEMS)
        return [item.text for item in items]

    # Переход на страницу оформления заказа
    @allure.step(
            "Нажимаем на кнопку и переходим на страницу оформления заказа"
            )
    def click_checkout(self) -> CheckoutPage:
        """
        Метод позволяет перейти на страницу оформления заказа

        :return: Объект CheckoutPage
        """
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT)).click()
        return CheckoutPage(self.driver)
