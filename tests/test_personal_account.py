from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from urls import BASE_URL, LOGIN_URL, PROFILE_URL
from locators import MainPageLocators, LoginPageLocators, ProfilePageLocators
from data import TestUser


class TestPersonalAccount:
    def test_navigate_to_personal_account(self, driver):
        """2.3.1. Проверка перехода по клику на «Личный кабинет»"""
        driver.get(LOGIN_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(TestUser.EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        wait.until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_LINK))
        assert driver.current_url == PROFILE_URL

    def test_navigate_from_account_to_constructor_by_button(self, driver):
        """2.3.2. Проверка перехода из личного кабинета в конструктор по клику на «Конструктор»"""
        driver.get(LOGIN_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(TestUser.EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_LINK))

        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()
        header = wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_HEADER))
        assert header.is_displayed() and driver.current_url == BASE_URL

    def test_navigate_from_account_to_constructor_by_logo(self, driver):
        """2.3.3. Проверка перехода из личного кабинета в конструктор по клику на логотип Stellar Burgers"""
        driver.get(LOGIN_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(TestUser.EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_LINK))

        driver.find_element(*MainPageLocators.LOGO).click()
        header = wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_HEADER))
        assert header.is_displayed() and driver.current_url == BASE_URL

    def test_logout_from_personal_account(self, driver):
        """2.4.1. Проверка выхода по кнопке «Выйти» в личном кабинете"""
        driver.get(LOGIN_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(TestUser.EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        logout_btn = wait.until(EC.element_to_be_clickable(ProfilePageLocators.LOGOUT_BUTTON))
        logout_btn.click()

        wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_HEADER))
        assert driver.current_url == LOGIN_URL