from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from urls import REGISTER_URL, LOGIN_URL
from locators import RegisterPageLocators, LoginPageLocators
from helpers import generate_email, generate_password

class TestRegistration:
    def test_successful_registration(self, driver):
        driver.get(REGISTER_URL)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)).send_keys("Никита")
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(generate_password(6))
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
        assert wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_HEADER)).is_displayed()

    def test_registration_short_password_error(self, driver):
        driver.get(REGISTER_URL)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)).send_keys("Никита")
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(generate_password(5))
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
        assert wait.until(EC.visibility_of_element_located(RegisterPageLocators.PASSWORD_ERROR)).is_displayed()
