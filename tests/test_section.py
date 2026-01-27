import logging

from locators import *
from data import *
from curl import *

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class TestSection:

    def test_sauce_sections(self, driver):
        #Переход на домашнюю страницу 
        driver.get(main_site)
        logger.info("Перешли на домашнюю страницу")
        
        #Ожидание и клик по вкладке "Соусы"
        sauce_tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(Locators.SAU_BUTTON)
        )
        sauce_tab.click()
        logger.info("Кликнули по вкладке «Соусы»")

        #Ждём появления класса (с частичным совпадением)
        WebDriverWait(driver, 10).until(
            lambda d: "tab_tab_type_current__" in sauce_tab.get_attribute("class")
        )
        logger.info("Ожидание добавления класса к вкладке выполнено")

        #Проверка добавления класса к родительскому элементу
        current_classes = sauce_tab.get_attribute("class")
        assert "tab_tab_type_current__" in current_classes, (
            f"Класс 'tab_tab_type_current__' не добавлен. "
            f"Текущие классы: {current_classes}"
        )
        logger.info("Класс 'tab_tab_type_current__' успешно добавлен к вкладке")

        #Ожидание появления элемента SAU_TEXT и прокрутка до него
        sau_text_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.SAU_TEXT)
        )
        logger.info("Элемент SAU_TEXT стал видимым")

        #Прокрутка до элемента, если он не в видимой области
        driver.execute_script("arguments[0].scrollIntoView();", sau_text_element)
        logger.info("Прокрутили страницу до элемента SAU_TEXT")

        #Дополнительная проверка: убедимся, что элемент действительно виден после прокрутки
        assert sau_text_element.is_displayed(), "Элемент SAU_TEXT не отображается после прокрутки"
        logger.info("Элемент SAU_TEXT отображается после прокрутки — тест пройден успешно")

    def test_filling_sections(self, driver):
        #Переход на домашнюю страницу 
        driver.get(main_site)
        logger.info("Перешли на домашнюю страницу")
        
        #Ожидание и клик по вкладке "Начинки"
        filling_tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(Locators.FIL_BUTTON)
        )
        filling_tab.click()
        logger.info("Кликнули по вкладке «Начинки»")

        #Ждём появления класса (с частичным совпадением)
        WebDriverWait(driver, 10).until(
            lambda d: "tab_tab_type_current__" in filling_tab.get_attribute("class")
        )
        logger.info("Ожидание добавления класса к вкладке выполнено")

        #Проверка добавления класса к родительскому элементу
        current_classes = filling_tab.get_attribute("class")
        assert "tab_tab_type_current__" in current_classes, (
            f"Класс 'tab_tab_type_current__' не добавлен. "
            f"Текущие классы: {current_classes}"
        )
        logger.info("Класс 'tab_tab_type_current__' успешно добавлен к вкладке")

        #Ожидание появления элемента FIL_TEXT и прокрутка до него
        fil_text_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.FIL_TEXT)
        )
        logger.info("Элемент FIL_TEXT стал видимым")

        #Прокрутка до элемента, если он не в видимой области
        driver.execute_script("arguments[0].scrollIntoView();", fil_text_element)
        logger.info("Прокрутили страницу до элемента FIL_TEXT")

        #Дополнительная проверка: убедимся, что элемент действительно виден после прокрутки
        assert fil_text_element.is_displayed(), "Элемент FIL_TEXT не отображается после прокрутки"
        logger.info("Элемент FIL_TEXT отображается после прокрутки — тест пройден успешно")

    def test_bread_sections(self, driver):
        #Переход на домашнюю страницу 
        driver.get(main_site)
        logger.info("Перешли на домашнюю страницу")

        #Переход на вкладку Соусы
        driver.find_element(*Locators.SAU_BUTTON).click()
        logger.info("Кликнули по вкладке «Соусы»")

        #Ожидание и клик по вкладке "Булки"
        bread_tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(Locators.BRE_BUTTON)
        )
        bread_tab.click()
        logger.info("Кликнули по вкладке «Булки»")
        
        #Ждём появления класса (с частичным совпадением)
        WebDriverWait(driver, 10).until(
            lambda d: "tab_tab_type_current__" in bread_tab.get_attribute("class")
        )
        logger.info("Ожидание добавления класса к вкладке выполнено")

        #Проверка добавления класса к родительскому элементу
        current_classes = bread_tab.get_attribute("class")
        assert "tab_tab_type_current__" in current_classes, (
            f"Класс 'tab_tab_type_current__' не добавлен. "
            f"Текущие классы: {current_classes}"
        )
        logger.info("Класс 'tab_tab_type_current__' успешно добавлен к вкладке")

        #Ожидание появления элемента BRE_TEXT и прокрутка до него
        bre_text_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Locators.BRE_TEXT)
        )
        logger.info("Элемент BRE_TEXT стал видимым")

        #Прокрутка до элемента, если он не в видимой области
        driver.execute_script("arguments[0].scrollIntoView();", bre_text_element)
        logger.info("Прокрутили страницу до элемента BRE_TEXT")

        #Дополнительная проверка: убедимся, что элемент действительно виден после прокрутки
        assert bre_text_element.is_displayed(), "Элемент BRE_TEXT не отображается после прокрутки"
        logger.info("Элемент BRE_TEXT отображается после прокрутки — тест пройден успешно")
        
