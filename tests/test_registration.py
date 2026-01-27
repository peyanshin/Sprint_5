import logging

from locators import *
from helper import *
from curl import *

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

class TestRegistrationWithNewCredentials:

    def test_success_registration(self, driver, registered_user):              #Проверка регистрации с корректными данными
        logger.info("Генерация данных регистрации")
        name = registered_user['name']
        email = registered_user['email']
        password = registered_user['password']

        logger.info("Шаг 1: Переход на домашнюю страницу и открытие формы регистрации")
        driver.get(main_site)
        driver.find_element(*Locators.PER_ACC_BUTTON).click()
        driver.find_element(*Locators.REG_BUTTON).click()

        logger.info("Шаг 2: Ввод данных регистрации")
        driver.find_element(*Locators.REG_NAME).send_keys(name)
        driver.find_element(*Locators.REG_EMAIL).send_keys(email)
        driver.find_element(*Locators.REG_PASSWORD).send_keys(password)

        logger.info("Шаг 3: Отправка формы регистрации")
        driver.find_element(*Locators.REG_FIN_BUTTON).click()

        logger.info("Шаг 4: Ожидание перенаправления на /login")
        wait = WebDriverWait(driver, 15)  #Увеличенный таймаут
        wait.until(EC.url_contains("/login"), message="Редирект на /login не произошёл")
        current_url = driver.current_url
        logger.info(f"Текущий URL: {current_url}")
        
        #Проверка наличия /login в URL
        assert "/login" in current_url, f"Не произошло перенаправление на /login. URL: {current_url}"

        logger.info("Перенаправление на /login подтверждено")

        logger.info("Шаг 5: Ввод данных для входа")
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(Locators.LOG_EMAIL))
        driver.find_element(*Locators.LOG_EMAIL).send_keys(email)
        driver.find_element(*Locators.LOG_PASSWORD).send_keys(password)

        logger.info("Шаг 6: Нажатие кнопки входа")
        driver.find_element(*Locators.LOG_BUTTON).click()

        logger.info("Шаг 7: Переход в личный кабинет через PER_ACC_BUTTON")
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(Locators.PER_ACC_BUTTON))
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        logger.info("Шаг 8: Проверка данных в профиле")

        #Ожидание видимости полей профиля
        name_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.NAME_TEXT)
        )
        email_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.EMAIL_TEXT)
        )
        password_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.PASS_TEXT)
        )

        #Получение текущих значений (только для не-парольных полей)
        name_value = name_field.get_attribute("value")
        email_value = email_field.get_attribute("value")

        #Проверка соответствия данных
        assert name == name_value, (
            f"Имя в профиле не совпадает. Ожидалось: '{name}', найдено: '{name_value}'"
        )
        assert email == email_value, (
            f"Email в профиле не совпадает. Ожидалось: '{email}', найдено: '{email_value}'"
        )

        #Проверка, что поле пароля видно (без проверки value!)
        assert password_field.is_displayed(), "Поле пароля не отображается в профиле"
        logger.info("Данные профиля проверены успешно (пароль не проверялся из-за маскировки)")

class TestRegistrationWithWrongCredentials:

    def test_wrong_password_registration(self, driver, registered_user):                       #Проверка регистрации с неправильным паролем (5 символов)
        logger.info("Генерация данных регистрации")
        name = registered_user['name']
        email = registered_user['email']
        
        logger.info("Шаг 1: Переход на домашнюю страницу и открытие формы регистрации") 
        driver.get(main_site)
        driver.find_element(*Locators.PER_ACC_BUTTON).click()
        driver.find_element(*Locators.REG_BUTTON).click()

        logger.info("Шаг 2: Ввод данных регистрации")        
        driver.find_element(*Locators.REG_NAME).send_keys(name)
        driver.find_element(*Locators.REG_EMAIL).send_keys(email)
        driver.find_element(*Locators.REG_PASSWORD).send_keys('12345')
        
        logger.info("Шаг 3: Отправка формы регистрации")
        driver.find_element(*Locators.REG_FIN_BUTTON).click() 

        logger.info("Шаг 4: Проверка появления сообщения об ошибке")
        #Явное ожидание появления элемента с сообщением об ошибке
        error_element = WebDriverWait(driver, 3).until(
            EC.visibility_of_element_located(Locators.WRO_PASSWORD),
            message="Элемент с сообщением 'Некорректный пароль' не появился в течение 3 секунд"
        )
        
        #Проверка видимости элемента (assert вместо try/except)
        assert error_element.is_displayed(), (
            "Элемент с сообщением об ошибке найден, но не виден на странице"
        )
        
        logger.info("Сообщение об ошибке 'Некорректный пароль' успешно отображено")
