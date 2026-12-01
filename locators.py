from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка «Войти в аккаунт» на главной странице
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    # Кнопка «Личный Кабинет» в шапке сайта
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']/ancestor::a")
    # Кнопка «Конструктор» в шапке сайта
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']/ancestor::a")
    # Логотип Stellar Burgers в шапке сайта
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]/a")
    # Кнопка «Оформить заказ» (видна авторизованному пользователю на главной)
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    # Заголовок «Соберите бургер» в конструкторе
    CONSTRUCTOR_HEADER = (By.XPATH, "//h1[text()='Соберите бургер']")

    # Вкладка «Булки» в конструкторе
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/parent::div")
    # Вкладка «Соусы» в конструкторе
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::div")
    # Вкладка «Начинки» в конструкторе
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/parent::div")
    # Класс активной вкладки конструктора
    ACTIVE_TAB_CLASS = "tab_tab_type_current__2BEPc"


class LoginPageLocators:
    # Заголовок «Вход» на странице авторизации
    LOGIN_HEADER = (By.XPATH, "//h2[text()='Вход']")
    # Поле ввода «Email» на странице входа
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    # Поле ввода «Пароль» на странице входа
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    # Кнопка «Войти» в форме авторизации
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")


class RegisterPageLocators:
    # Заголовок «Регистрация»
    REGISTER_HEADER = (By.XPATH, "//h2[text()='Регистрация']")
    # Поле ввода «Имя» в форме регистрации
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    # Поле ввода «Email» в форме регистрации
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    # Поле ввода «Пароль» в форме регистрации
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    # Кнопка «Зарегистрироваться»
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    # Сообщение об ошибке «Некорректный пароль»
    PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")
    # Ссылка «Войти» внизу формы регистрации
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


class ForgotPasswordPageLocators:
    # Ссылка «Войти» в форме восстановления пароля
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


class ProfilePageLocators:
    # Ссылка «Профиль» в личном кабинете
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")
    # Кнопка «Выход» в личном кабинете
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")