from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from urls import BASE_URL
from locators import MainPageLocators


class TestConstructor:
    def test_switch_to_sauces_tab(self, driver):
        """2.5.2. Проверка перехода к разделу «Соусы»"""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        sauces_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.SAUCES_TAB))
        sauces_tab.click()

        assert MainPageLocators.ACTIVE_TAB_CLASS in sauces_tab.get_attribute("class")

    def test_switch_to_fillings_tab(self, driver):
        """2.5.3. Проверка перехода к разделу «Начинки»"""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        fillings_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.FILLINGS_TAB))
        fillings_tab.click()

        assert MainPageLocators.ACTIVE_TAB_CLASS in fillings_tab.get_attribute("class")

    def test_switch_to_buns_tab(self, driver):
        """2.5.1. Проверка перехода к разделу «Булки» (после переключения на «Соусы»)"""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        sauces_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.SAUCES_TAB))
        sauces_tab.click()

        buns_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.BUNS_TAB))
        buns_tab.click()

        assert MainPageLocators.ACTIVE_TAB_CLASS in buns_tab.get_attribute("class")