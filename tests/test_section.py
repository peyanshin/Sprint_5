from locators import *
from data import *
from curl import *

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestSection:

    def test_sauce_sections(self, driver):
        #Переход на домашнюю страницу 
        driver.get(main_site)
        
        #Ожидание и клик по вкладке "Соусы" (родительский div)
        sauce_tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//div[contains(@class, 'tab_tab') and .//span[text()='Соусы']]"
            ))
        )
        sauce_tab.click()

        #Ждём появления класса (с частичным совпадением)
        WebDriverWait(driver, 10).until(
            lambda d: "tab_tab_type_current__" in sauce_tab.get_attribute("class")
        )

        #Проверка добавления класса к родительскому элементу
        current_classes = sauce_tab.get_attribute("class")
        assert "tab_tab_type_current__" in current_classes, (
            f"Класс 'tab_tab_type_current__' не добавлен. "
            f"Текущие классы: {current_classes}"
        )

        #Ожидание появления элемента SAU_TEXT и прокрутка до него
        try:
            #Явное ожидание видимости элемента (с таймаутом)
            sau_text_element = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located(Locators.SAU_TEXT)
            )
            
            #Прокрутка до элемента, если он не в видимой области
            driver.execute_script("arguments[0].scrollIntoView();", sau_text_element)
            
            #Дополнительная проверка: убедимся, что элемент действительно виден после прокрутки
            assert sau_text_element.is_displayed(), "Элемент SAU_TEXT не отображается после прокрутки"
            
            print()
            print("test_sauce_sections - Тест пройден. Вкладка «Соусы» открылась, страница пролисталась до элемента SAU_TEXT")
            
        except TimeoutException:
            print()
            print("test_sauce_sections - Тест не пройден. Элемент SAU_TEXT не найден в течение 10 секунд")
            raise
        except Exception as e:
            print()
            print(f"test_sauce_sections - Тест не пройден. Произошла ошибка: {str(e)}")
            raise

    def test_filling_sections(self, driver):
        #Переход на домашнюю страницу 
        driver.get(main_site)
        
        #Ожидание и клик по вкладке "Начинки" (родительский div)
        filling_tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//div[contains(@class, 'tab_tab') and .//span[text()='Начинки']]"
            ))
        )
        filling_tab.click()

        #Ждём появления класса (с частичным совпадением)
        WebDriverWait(driver, 10).until(
            lambda d: "tab_tab_type_current__" in filling_tab.get_attribute("class")
        )

        #Проверка добавления класса к родительскому элементу
        current_classes = filling_tab.get_attribute("class")
        assert "tab_tab_type_current__" in current_classes, (
            f"Класс 'tab_tab_type_current__' не добавлен. "
            f"Текущие классы: {current_classes}"
        )

        #Ожидание появления элемента FIL_TEXT и прокрутка до него
        try:
            #Явное ожидание видимости элемента (с таймаутом)
            fil_text_element = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located(Locators.FIL_TEXT)
            )
            
            #Прокрутка до элемента, если он не в видимой области
            driver.execute_script("arguments[0].scrollIntoView();", fil_text_element)
            
            #Дополнительная проверка: убедимся, что элемент действительно виден после прокрутки
            assert fil_text_element.is_displayed(), "Элемент FIL_TEXT не отображается после прокрутки"
            
            print()
            print("test_filling_sections - Тест пройден. Вкладка «Начинки» открылась, страница пролисталась до элемента FIL_TEXT")
            
        except TimeoutException:
            print()
            print("test_filling_sections - Тест не пройден. Элемент FIL_TEXT не найден в течение 10 секунд")
            raise
        except Exception as e:
            print()
            print(f"test_filling_sections - Тест не пройден. Произошла ошибка: {str(e)}")
            raise

    def test_bread_sections(self, driver):
        #Переход на домашнюю страницу 
        driver.get(main_site)

        #Переход на вкладку Соусы
        driver.find_element(*Locators.SAU_BUTTON).click()

        #Ожидание и клик по вкладке "Булки" (родительский div)
        bread_tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//div[contains(@class, 'tab_tab') and .//span[text()='Булки']]"
            ))
        )
        bread_tab.click()
        
        #Ждём появления класса (с частичным совпадением)
        WebDriverWait(driver, 10).until(
            lambda d: "tab_tab_type_current__" in bread_tab.get_attribute("class")
        )

        #Проверка добавления класса к родительскому элементу
        current_classes = bread_tab.get_attribute("class")
        assert "tab_tab_type_current__" in current_classes, (
            f"Класс 'tab_tab_type_current__' не добавлен. "
            f"Текущие классы: {current_classes}"
        )

        #Ожидание появления элемента BRE_TEXT и прокрутка до него
        try:
            #Явное ожидание видимости элемента (с таймаутом)
            bre_text_element = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located(Locators.BRE_TEXT)
            )
            
            #Прокрутка до элемента, если он не в видимой области
            driver.execute_script("arguments[0].scrollIntoView();", bre_text_element)
            
            #Дополнительная проверка: убедимся, что элемент действительно виден после прокрутки
            assert bre_text_element.is_displayed(), "Элемент BRE_TEXT не отображается после прокрутки"
            
            print()
            print("test_bread_sections - Тест пройден. Вкладка «Булки» открылась, страница пролисталась до элемента BRE_TEXT")
            
        except TimeoutException:
            print()
            print("test_bread_sections - Тест не пройден. Элемент BRE_TEXT не найден в течение 10 секунд")
            raise
        except Exception as e:
            print()
            print(f"test_bread_sections - Тест не пройден. Произошла ошибка: {str(e)}")
            raise