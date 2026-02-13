from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.registration_locators import RegistrationLocators
from data import UserInfo
from faker import Faker


class TestRegistration:
    # Тесты: проверка функциональности «Регистрация пользователя»

    def test_successful_registration(self, driver):  # Успешная регистрация пользователя
        fake = Faker('en_US')

        driver.get(RegistrationLocators.main_page)

        # 1. Нажать «Вход и регистрация»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.registration_button)).click()

        # 2. Нажать «Нет аккаунта»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.no_account_button)).click()

        # 3. Заполнить поля регистрации и нажать «Создать аккаунт»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.email_address)).send_keys(fake.email())
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_field)).send_keys(UserInfo.password)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_repeat_field)).send_keys(UserInfo.password)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.create_account_button)).click()

        # 4. Проверка успешности регистрации: есть ли переход на домашнюю страницу, где выводится аватар пользователя и имя User.
        assert WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.user_avatar)).is_displayed()
        assert WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.user_name)).text == "User."


    def test_registration_with_invalid_email(self, driver):  # Регистрация пользователя с некорректным email
        
        driver.get(RegistrationLocators.main_page)

        # 1. Нажать «Вход и регистрация»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.registration_button)).click()

        # 2. Нажать «Нет аккаунта»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.no_account_button)).click()

        # 3. Заполнить поля регистрации и нажать «Создать аккаунт»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.email_address)).send_keys(UserInfo.not_correct_email)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_field)).send_keys(UserInfo.password)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_repeat_field)).send_keys(UserInfo.password)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.create_account_button)).click()

        # 4. Проверить: поля Email, «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка»
        email_error = WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.email_field_error))
        password_error = WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_field_error))
        repeat_password_error = WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.repeat_password_field_error))

        assert email_error.value_of_css_property("border") == '0.8px solid rgb(255, 105, 114)'
        assert password_error.value_of_css_property("border") == '0.8px solid rgb(255, 105, 114)'
        assert repeat_password_error.value_of_css_property("border") == '0.8px solid rgb(255, 105, 114)'
        assert driver.find_element(RegistrationLocators.email_error_message).text == "Ошибка"


    def test_registration_existing_user(self, driver):  # Регистрация уже существующего пользователя

        driver.get(RegistrationLocators.main_page)

        # 1. Нажать «Вход и регистрация»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.registration_button)).click()

        # 2. Нажать «Нет аккаунта»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.no_account_button)).click()

        # 3. Заполнить поля регистрации и нажать «Создать аккаунт»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.email_address)).send_keys(UserInfo.correct_email)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_field)).send_keys(UserInfo.password)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_repeat_field)).send_keys(UserInfo.password)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.create_account_button)).click()

        #4. Проверить поля Email, «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка»
        email_error = WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.email_field_error))
        password_error = WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_field_error))
        repeat_password_error = WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.repeat_password_field_error))

        assert email_error.value_of_css_property("border") == '0.8px solid rgb(255, 105, 114)'
        assert password_error.value_of_css_property("border") == '0.8px solid rgb(255, 105, 114)'
        assert repeat_password_error.value_of_css_property("border") == '0.8px solid rgb(255, 105, 114)'
        assert driver.find_element(RegistrationLocators.email_error_message).text == "Ошибка"