import pytest                                                                  #   V
import time                                                                    #   V
from curl import *                                                             #   V
from data import *                                                             #   V
from locators import *                                                         #   V
from helper import *

from selenium import webdriver                                                 #   V
from selenium.webdriver.chrome.options import Options                          #   V

@pytest.fixture(scope="function")                                              #   V
#Открывает окно браузера
def driver():                                                                  #   V
    options = Options()                                                        #   V
    options.add_argument("--window-size=2200,1100")                            #   V
    options.add_experimental_option("prefs", {                                 #   V
            "profile.password_manager_leak_detection": False                   #   V
        })
    browser = webdriver.Chrome(options=options)                                #   V
    browser.get(main_site)                                                     #   V
    yield browser      
    
    time.sleep(1)
                                                            #   V
    browser.quit()                                                             #   V

@pytest.fixture(scope='session')                                               #   V
#Генерирует и возвращает данные зарегистрированного пользователя
def registered_user():
    name = generate_random_name()
    email, password = generate_registration_data()
    return {
        'name': name,
        'email': email,
        'password': password
    }

@pytest.fixture
def login(driver): #Фикстура для авторизации пользователя
    
    driver.find_element(*Locators.EMAIL).send_keys(Credentials.email) #Вводим email в поле "Email"
    driver.find_element(*Locators.PASSWORD).send_keys(Credentials.password) #Вводим Пароль в поле "Пароль"
    driver.find_element(*Locators.REGISTER_BUTTON).click()

    return driver
