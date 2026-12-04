import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from internet_store_refined.pages_refined.product_catalog_page_refined import (
    ProductCatalogPage
)


@allure.epic("Страница авторизации")
class LoginPage:

    LOGIN = (By.ID, "user-name")
    PAROL = (By.ID, "password")
    LOGBTN = (By.ID, "login-button")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Вводим логин пользователя")
    def enter_username(self, username: str) -> None:
        """
        Метод вводит логин пользователя

        :param username: Логин пользователя (строка)
        :return: None
        """
        user = self.wait.until(EC.element_to_be_clickable(
            self.LOGIN))
        user.clear()
        user.send_keys(username)

    @allure.step("Вводим пароль")
    def enter_password(self, passwrd: str) -> None:
        """
        Метод вводит пароль пользователя

        :param passwrd: Пароль пользователя (строка)
        :return: None
        """
        password_field = self.wait.until(EC.element_to_be_clickable(
            self.PAROL))
        password_field.clear()
        password_field.send_keys(passwrd)

    @allure.step("Нажимаем на кнопку и переходим в каталог товаров")
    def click_button(self) -> ProductCatalogPage:
        """
        Метод нажимает на кнопку входа и переходит на страницу
        каталога товаров

        :return: Объект ProductCatalogPage
        """
        log_btn = self.wait.until(EC.element_to_be_clickable(
            self.LOGBTN))
        log_btn.click()
        return ProductCatalogPage(self.driver)
