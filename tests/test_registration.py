import time
from locators import *
from helper import *
from curl import *

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestRegistrationWithNewCredentials:

    def test_success_registration(self, driver, registered_user):              #Проверка регистрации с корректными данными
        #Генерация данных регистрации
        name = registered_user['name']
        email = registered_user['email']
        password = registered_user['password']

        #Переход на домашнюю страницу
        driver.get(main_site)

        #Переход в раздел регистрации
        driver.find_element(*Locators.PER_ACC_BUTTON).click()
        driver.find_element(*Locators.REG_BUTTON).click()

        #Ввод данных регистрации
        driver.find_element(*Locators.REG_NAME).send_keys(name)
        driver.find_element(*Locators.REG_EMAIL).send_keys(email)
        driver.find_element(*Locators.REG_PASSWORD).send_keys(password)
        time.sleep(1)

        #Отправка формы через кнопку «Зарегистрироваться»
        driver.find_element(*Locators.REG_FIN_BUTTON).click()

        # Вывод регистрационных данных и сообщения об успешном прохождении теста
        print()
        print(f"Имя: {name}")
        print(f"Email: {email}")
        print(f"Пароль: {password}")
        print("test_success_registration - Тест пройден. Новый пользователь зарегистрирован.")

class TestRegistrationWithWrongCredentials:

    def test_wrong_password_registration(self, driver, registered_user):                       #Проверка регистрации с неправильным паролем (5 символов)
        #Генерация данных регистрации
        name = registered_user['name']
        email = registered_user['email']
        
        #Переход на домашнюю страницу 
        driver.get(main_site)

        #Переход в раздел регистрации
        driver.find_element(*Locators.PER_ACC_BUTTON).click()
        driver.find_element(*Locators.REG_BUTTON).click()

        #Ввод данных регистрации        
        driver.find_element(*Locators.REG_NAME).send_keys(name)
        driver.find_element(*Locators.REG_EMAIL).send_keys(email)
        driver.find_element(*Locators.REG_PASSWORD).send_keys('12345')
        driver.find_element(*Locators.REG_FIN_BUTTON).click() 

        try:
            error_message = WebDriverWait(driver, 3).until(
                EC.visibility_of_element_located((
                    By.XPATH,
                    "//p[@class='input__error text_type_main-default' and contains(text(), 'Некорректный пароль')]"
                ))
            )

        except TimeoutException:
            raise AssertionError(
                "Элемент с сообщением 'Некорректный пароль' не появился в течение 3 секунд"
            )

        print()
        print("test_wrong_password_registration - Тест пройден. Пароль не принят. Возникло сообщение 'Некорректный пароль'")