from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.registration_locators import RegistrationLocators
from tests.data import UserInfo


class TestCreateAd:
    def test_creation_by_unauthorized_user(self, driver):  # Создание объявления неавторизованным пользователем

        driver.get(RegistrationLocators.main_page)

        # 1. Нажать «Разместить объявление»
        driver.find_element(RegistrationLocators.place_an_ad_button).click()

        # 2. Проверка есть ли окно с заголовком «Чтобы разместить объявление, авторизуйтесь»
        assert WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.window_to_post_msg)).text == "Чтобы разместить объявление, авторизуйтесь"


    def test_creation_by_authorized_user(self, driver):  # Создание объявления авторизованным пользователем

        driver.get(RegistrationLocators.main_page)

        # 1. Нажать «Вход и регистрация»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.registration_button)).click()

        # 2. Заполнить все поля формы авторизации и нажать «Войти»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.email_address)).send_keys(UserInfo.correct_email)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.password_field)).send_keys(UserInfo.password)
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.login_button)).click()

        # 3. Нажать «Разместить объявление»
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.user_avatar))
        WebDriverWait(driver, 7).until(EC.element_to_be_clickable(RegistrationLocators.place_an_ad_button)).click()

        # 4. Заполнить все поля: «Название», «Описание товара», «Стоимость» — стоимость должна быть указана в числовом формате
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.product_name)).send_keys(UserInfo.name_product)
        driver.find_element(RegistrationLocators.product_description).send_keys(UserInfo.description)
        driver.find_element(RegistrationLocators.product_price).send_keys(UserInfo.price)

        # 5. Выбрать «Категорию» и «Город»
        driver.find_element(RegistrationLocators.dropdown_categories).click()
        driver.find_element(RegistrationLocators.select_categories).click()
        driver.find_element(RegistrationLocators.dropdown_city).click()
        driver.find_element(RegistrationLocators.select_city).click()

        # 6. Выбрать «Состояние товара»
        driver.find_element(RegistrationLocators.product_status).click()

        # 7. Нажать «Опубликовать»
        driver.find_element(RegistrationLocators.publish_button).click()

        # 8. Скролл вверх и переход в профиль пользователя
        driver.execute_script("window.scrollTo(0, 0);")
        WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.main_page))
        WebDriverWait(driver, 7).until(EC.element_to_be_clickable(RegistrationLocators.user_avatar)).click()

        assert WebDriverWait(driver, 7).until(EC.visibility_of_element_located(RegistrationLocators.name_product_home)).text == UserInfo.name_product