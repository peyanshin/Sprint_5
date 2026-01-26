from locators import *
from data import *
from curl import *
import time

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestLoginWithCredentials:

    def test_success_login_from_private_button(self, driver):                                     #Вход через кнопку Личный кабинет
        #Переход на домашнюю страницу         
        driver.get(main_site)

        #Переход в Личный кабинет
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Ввод данных регистрации        
        driver.find_element(*Locators.LOG_EMAIL).send_keys(Credentials.email)
        driver.find_element(*Locators.LOG_PASSWORD).send_keys(Credentials.password)

        #Отправка формы через кнопку Войти        
        driver.find_element(*Locators.LOG_BUTTON).click() 
        time.sleep(1)

        #Проверка перехода на главную страницу после нажатия на кнопку Войти
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )
        assert driver.current_url == "https://stellarburgers.education-services.ru/", \
            "ОШИБКА!!! Не произошёл переход на главную страницу после авторизации"

        #Повторное нажатие на кнопку «Личный кабинет»
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Ожидание перехода на страницу профиля
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/account/profile")
        )

        # Финальная проверка URL профиля
        assert driver.current_url == "https://stellarburgers.education-services.ru/account/profile", \
            "ОШИБКА!!! Не произошёл переход на страницу профиля после повторного нажатия кнопки «Личный кабинет»"
        print()
        print("test_success_login_from_private_button - Тест пройден. Вход через кнопку Личный кабинет произошёл")

    def test_success_login_from_enter_button(self, driver):                                     #Вход через кнопку Войти в аккаунт
        #Переход на домашнюю страницу         
        driver.get(main_site)

        #Переход в Личный кабинет
        driver.find_element(*Locators.SIG_ACC_BUTTON).click()

        #Ввод данных регистрации        
        driver.find_element(*Locators.LOG_EMAIL).send_keys(Credentials.email)
        driver.find_element(*Locators.LOG_PASSWORD).send_keys(Credentials.password)

        #Отправка формы через кнопку Войти        
        driver.find_element(*Locators.LOG_BUTTON).click() 
        time.sleep(1)

        #Проверка перехода на главную страницу после нажатия на кнопку Войти
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )
        assert driver.current_url == "https://stellarburgers.education-services.ru/", \
            "ОШИБКА!!! Не произошёл переход на главную страницу после авторизации"

        #Повторное нажатие на кнопку «Личный кабинет»
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Ожидание перехода на страницу профиля
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/account/profile")
        )

        # Финальная проверка URL профиля
        assert driver.current_url == "https://stellarburgers.education-services.ru/account/profile", \
            "ОШИБКА!!! Не произошёл переход на страницу профиля после повторного нажатия кнопки «Личный кабинет»"
        print()
        print("test_success_login_from_enter_button - Тест пройден. Вход через кнопку Войти в аккаунт произошёл")

    def test_success_login_from_registration_button(self, driver):                                     #Вход через форму регистрации
        #Переход на домашнюю страницу         
        driver.get(main_site)

        #Переход через кнопку Войти в аккаунт и кнопку Зарегистрироваться
        driver.find_element(*Locators.SIG_ACC_BUTTON).click()
        driver.find_element(*Locators.REG_BUTTON).click()
        driver.find_element(*Locators.LOG_REG_BUTTON).click()

        #Ввод данных регистрации        
        driver.find_element(*Locators.REG_EMAIL).send_keys(Credentials.email)
        driver.find_element(*Locators.REG_PASSWORD).send_keys(Credentials.password)

        #Отправка формы через кнопку Войти        
        driver.find_element(*Locators.LOG_BUTTON).click() 
        time.sleep(1)

        #Проверка перехода на главную страницу после нажатия на кнопку Войти
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )
        assert driver.current_url == "https://stellarburgers.education-services.ru/", \
            "ОШИБКА!!! Не произошёл переход на главную страницу после авторизации"

        #Повторное нажатие на кнопку «Личный кабинет»
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Ожидание перехода на страницу профиля
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/account/profile")
        )

        # Финальная проверка URL профиля
        assert driver.current_url == "https://stellarburgers.education-services.ru/account/profile", \
            "ОШИБКА!!! Не произошёл переход на страницу профиля после повторного нажатия кнопки «Личный кабинет»"
        print()
        print("test_success_login_from_registration_button - Тест пройден. Вход через кнопку форму регистрации произошёл")

    def test_success_login_from_recovery_button(self, driver):                                     #Вход через форму Восстановить пароль
        #Переход на домашнюю страницу         
        driver.get(main_site)

        #Переход через кнопку Войти в аккаунт и кнопку Восстановить пароль
        driver.find_element(*Locators.SIG_ACC_BUTTON).click()
        driver.find_element(*Locators.FOG_PAS_BUTTON).click()
        driver.find_element(*Locators.LOG_REC_BUTTON).click()        

        #Ввод данных регистрации        
        driver.find_element(*Locators.REG_EMAIL).send_keys(Credentials.email)
        driver.find_element(*Locators.REG_PASSWORD).send_keys(Credentials.password)

        #Отправка формы через кнопку Войти        
        driver.find_element(*Locators.LOG_BUTTON).click() 
        time.sleep(1)
        
        #Проверка перехода на главную страницу после нажатия на кнопку Войти
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )
        assert driver.current_url == "https://stellarburgers.education-services.ru/", \
            "ОШИБКА!!! Не произошёл переход на главную страницу после авторизации"

        #Повторное нажатие на кнопку «Личный кабинет»
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Ожидание перехода на страницу профиля
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/account/profile")
        )

        # Финальная проверка URL профиля
        assert driver.current_url == "https://stellarburgers.education-services.ru/account/profile", \
            "ОШИБКА!!! Не произошёл переход на страницу профиля после повторного нажатия кнопки «Личный кабинет»"
        
        print()
        print("test_success_login_from_recovery_button - Тест пройден. Вход через кнопку форму форму Восстановить пароль произошёл")
