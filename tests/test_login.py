from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.registration_locators import RegistrationLocators
from data import UserInfo


class TestLogin:
    def test_user_login(self, driver):
        #Login пользователя

        driver.get(RegistrationLocators.main_page)

        # 1. Нажать кнопку «Вход и регистрация».
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.registration_button)).click()

        # 2. Заполнить все поля формы авторизации и нажать кнопку «Войти».
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.email_address)).send_keys(UserInfo.correct_email)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_field)).send_keys(UserInfo.password)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.login_button)).click()

        # 3. Проверить, что произошёл переход на главную страницу, в правом верхнем углу около кнопки «Разместить объявление» отображается аватар пользователя и имя User.
        assert WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.user_avatar)).is_displayed()
        assert WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.user_name)).text == "User."


    def test_user_logout(self, driver):
        #Logout пользователя

        driver.get(RegistrationLocators.main_page)

        # 1. Нажать кнопку «Вход и регистрация».
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.registration_button)).click()

        # 2. Заполнить все поля формы авторизации и нажать кнопку «Войти».
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.email_address)).send_keys(UserInfo.correct_email)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_field)).send_keys(UserInfo.password)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.login_button)).click()

        # 3. Нажать кнопку «Выйти».
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.logout_button)).click()

        # 4. Проверить, что в правом верхнем углу около кнопки «Разместить объявление», теперь отображается кнопка «Вход и регистрация».
        assert WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.registration_button)).text == "Вход и регистрация"