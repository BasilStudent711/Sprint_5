from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from urls import BASE_URL, REGISTER_URL, FORGOT_PASSWORD_URL
from locators import (
    MainPageLocators,
    LoginPageLocators,
    RegisterPageLocators,
    ForgotPasswordPageLocators,
)
from data import TestUser


class TestLogin:
    def test_login_from_main_page_button(self, driver):
        """2.2.1. Вход по кнопке «Войти в аккаунт» на главной странице"""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON_MAIN)).click()
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(TestUser.EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()

        order_button = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_button.is_displayed()

    def test_login_from_personal_account_button(self, driver):
        """2.2.2. Вход через кнопку «Личный кабинет» в шапке"""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(TestUser.EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()

        order_button = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_button.is_displayed()

    def test_login_from_registration_form(self, driver):
        """2.2.3. Вход через кнопку «Войти» в форме регистрации"""
        driver.get(REGISTER_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(RegisterPageLocators.LOGIN_LINK)).click()
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(TestUser.EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()

        order_button = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_button.is_displayed()

    def test_login_from_forgot_password_form(self, driver):
        """2.2.4. Вход через кнопку «Войти» в форме восстановления пароля"""
        driver.get(FORGOT_PASSWORD_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(ForgotPasswordPageLocators.LOGIN_LINK)).click()
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(TestUser.EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()

        order_button = wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert order_button.is_displayed()