from locators import *
from data import *
from curl import *
import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestEnterToProfilePage:

    def test_success_enter_profile_from_main_page(self, driver):                                     #Переход через кнопку Личный кабинет
        #Переход на домашнюю страницу         
        driver.get(main_site)

        #Переход в Личный кабинет
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Ввод данных регистрации        
        driver.find_element(*Locators.REG_EMAIL).send_keys(Credentials.email)
        driver.find_element(*Locators.REG_PASSWORD).send_keys(Credentials.password)

        #Отправка формы через кнопку Войти        
        driver.find_element(*Locators.LOG_BUTTON).click() 

        #Повторное нажатие на кнопку «Личный кабинет» (вход в профиль)
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Ожидание перехода на страницу профиля
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/account/profile")
        )

        # Финальная проверка URL профиля
        assert driver.current_url == "https://stellarburgers.education-services.ru/account/profile", \
            "ОШИБКА!!! Не произошёл переход на страницу профиля после повторного нажатия кнопки «Личный кабинет»"
        print()
        print("test_success_enter_profile_from_main_page - Тест пройден. Переход через кнопку Личный кабинет произошёл")
        

class TestEnterToDesignerPage:

    def test_success_enter_designer_from_profile(self, driver):                                     #Вход в Конструктор из Личного кабинета
        #Переход на домашнюю страницу         
        driver.get(main_site)

        #Переход в Личный кабинет
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Ввод данных регистрации        
        driver.find_element(*Locators.REG_EMAIL).send_keys(Credentials.email)
        driver.find_element(*Locators.REG_PASSWORD).send_keys(Credentials.password)

        #Отправка формы через кнопку Войти        
        driver.find_element(*Locators.LOG_BUTTON).click() 

        #Повторное нажатие на кнопку «Личный кабинет» (вход в профиль)
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Переход в конствруктор
        driver.find_element(*Locators.MAI_LOG_BUTTON).click()        

        #Ожидание перехода на страницу профиля
        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/")
        )

        # Финальная проверка URL профиля
        assert driver.current_url == "https://stellarburgers.education-services.ru/", \
            "ОШИБКА!!! Не произошёл переход на страницу Конструктора из «Личный кабинет»"
        print()
        print("test_success_enter_designer_from_profile - Тест пройден. Вход в Конструктор из Личного кабинета произошёл")
         
class TestExitFromProfilePage:

    def test_success_exit_from_profile(self, driver):                                               #Выход из Личного кабинета
        #Переход на домашнюю страницу         
        driver.get(main_site)

        #Переход в Личный кабинет
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Ввод данных регистрации        
        driver.find_element(*Locators.REG_EMAIL).send_keys(Credentials.email)
        driver.find_element(*Locators.REG_PASSWORD).send_keys(Credentials.password)

        #Отправка формы через кнопку Войти        
        driver.find_element(*Locators.LOG_BUTTON).click() 

        #Повторное нажатие на кнопку «Личный кабинет» (вход в профиль)
        driver.find_element(*Locators.PER_ACC_BUTTON).click()

        #Переход на страницу Входа при нажатии на кнопку Выход в Личном кабинете
        # Ожидание кликабельности кнопки
        exit_button = WebDriverWait(driver, 2).until(
            EC.element_to_be_clickable(Locators.EXI_BUTTON),
            message="Кнопка «Выход» не стала кликабельной в течение 10 секунд"
        )
        exit_button.click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be("https://stellarburgers.education-services.ru/login"),
            message="Не произошёл переход на страницу входа"
        )

        assert driver.current_url == "https://stellarburgers.education-services.ru/login", \
            "ОШИБКА!!! Не произошёл переход на страницу входа из «Личный кабинет»"
        print()
        print("test_success_exit_from_profile - Тест пройден. Переход на страницу Входа при нажатии на кнопку Выход в Личном кабинете произошёл")