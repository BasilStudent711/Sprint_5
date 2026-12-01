from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from urls import LOGIN_URL, PROFILE_URL, BASE_URL
from locators import MainPageLocators, LoginPageLocators, ProfilePageLocators

class TestPersonalAccount:
    def test_navigate_to_personal_account(self, driver):
        driver.get(LOGIN_URL)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys("nikitatoller557@yandex.ru")
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("moskva2000")
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        assert wait.until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_LINK)).is_displayed()

    def test_navigate_from_account_to_constructor_by_button(self, driver):
        driver.get(LOGIN_URL)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys("nikitatoller557@yandex.ru")
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("moskva2000")
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_LINK))
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()
        assert wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_HEADER)).is_displayed()

    def test_navigate_from_account_to_constructor_by_logo(self, driver):
        driver.get(LOGIN_URL)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys("nikitatoller557@yandex.ru")
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("moskva2000")
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.PROFILE_LINK))
        driver.find_element(*MainPageLocators.LOGO).click()
        assert wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_HEADER)).is_displayed()

    def test_logout_from_personal_account(self, driver):
        driver.get(LOGIN_URL)
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys("nikitatoller557@yandex.ru")
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("moskva2000")
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT_BUTTON).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        logout_btn = wait.until(EC.element_to_be_clickable(ProfilePageLocators.LOGOUT_BUTTON))
        logout_btn.click()
        assert wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_HEADER)).is_displayed()
