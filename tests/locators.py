from selenium.webdriver.common.by import By

class Locators:
    #Локаторы входа и выхода
    PER_ACC_BUTTON = (By.XPATH, "//p[contains(@class, 'AppHeader_header__linkText__3q_va') and text()='Личный Кабинет']") #кнопка Личный кабинет                                  V
    SIG_ACC_BUTTON = (By.XPATH, "//*[text()='Войти в аккаунт']") #кнопка Войти в аккаунт                                                                                          V
    LOG_EMAIL = (By.CSS_SELECTOR, "div.input.input_type_text.input_size_default > input[type='text'][name='name']") #поле ввода Email в окне Личный кабинет                       V
    LOG_PASSWORD = (By.CSS_SELECTOR, "div.input.input_type_password.input_size_default > input[type='password'][name='Пароль']") #поле ввода Пароля в окне Личный кабинет         V
    LOG_BUTTON = (By.XPATH, "//button[text()='Войти']") #кнопка Войти в окне Личный кабинет                                                                                       V
    EXI_BUTTON = (By.XPATH, "//button[contains(@class, 'Account_button') and text()='Выход']") #кнопка Выход в окне Профиля                                                       V
    NAME_TEXT = (By.XPATH, "//label[contains(text(), 'Имя')]/following-sibling::input[@name='Name']") #поле имя в Профиле                                                         V
    EMAIL_TEXT = (By.XPATH, "//label[contains(text(), 'Логин')]/following-sibling::input[@name='name']") #поле Email в Профиле                                                    V
    PASS_TEXT= (By.XPATH, "//label[contains(text(), 'Пароль')]/following-sibling::input[@name='name']") #поле Пароль в Профиле                                                    V
 
    #Локаторы окна регистрации
    REG_BUTTON = (By.CSS_SELECTOR, 'a.Auth_link__1fOlj[href="/register"]') #кнопка Зарегистрироваться                                                                             V
    REG_NAME = (By.XPATH, "//input[@name='name' and contains(@class, 'input__textfield')]") #поле ввода Имя в окне Регистрации                                                    V
    REG_EMAIL = (By.XPATH, "//label[text()='Email']/following-sibling::input") #поле ввода Email в окне Регистрации                                                               V
    REG_PASSWORD = (By.XPATH, "//label[text()='Пароль']/following-sibling::input") #поле ввода Пароля в окне Регистрации                                                          V
    REG_FIN_BUTTON = (By.XPATH, "button.button_button__33qZ0.button_button_type_primary__1O7Bx.button_button_size_medium__3zxIa") #кнопка Зарегистрироваться в окне Регистрации   V
    LOG_REG_BUTTON = (By.XPATH, "//a[@href='/login' and text()='Войти']") #кнопка Войти в окне Регистрации                                                                        V
    WRO_PASSWORD = (By.XPATH, "//p[@class='input__error text_type_main-default' and contains(text(), 'Некорректный пароль')]") #Появление подсказки Некорректный пароль           V
 
    #Локаторы окна восстановления пароля
    FOG_PAS_BUTTON = (By.XPATH, "//a[@href='/forgot-password' and text()='Восстановить пароль']") #кнопка Восстановить пароль                                                     V
    LOG_REC_BUTTON = (By.XPATH, "//a[@href='/login' and text()='Войти']") #кнопка Войти в окне Восстановление пароля                                                              V

    #Локаторы конструктора и шапки
    MAI_LOG_BUTTON = (By.XPATH, "//p[contains(@class, 'AppHeader_header__linkText') and text()='Конструктор']") #кнопка лого Stellar burger                                       V
    CON_BUTTON = (By.XPATH, "//*[text()='Конструктор']") #кнопка Конструктор                                                                                                      V

    BRE_BUTTON = (By.XPATH, "//div[contains(@class, 'tab_tab') and .//span[text()='Булки']]") #кнопка Булки в Конструкторе                                                        V
    BRE_TEXT=(By.XPATH, "//h2[contains(@class, 'text_type_main-medium') and text()='Булки']") #текст Булки в Конструкторе                                                         V

    SAU_BUTTON = (By.XPATH, "//div[contains(@class, 'tab_tab') and .//span[text()='Соусы']]") #кнопка Соус в Конструкторе                                                         V
    SAU_TEXT = (By.XPATH, "//h2[contains(@class, 'text_type_main-medium') and text()='Соусы']") #текст Соусы в Конструкторе                                                       V

    FIL_BUTTON = (By.XPATH, "//div[contains(@class, 'tab_tab') and .//span[text()='Начинки']]") #кнопка Начинки в Конструкторе                                                    V
    FIL_TEXT = (By.XPATH, "//h2[contains(@class, 'text_type_main-medium') and text()='Начинки']") #текст Соусы в Конструкторе                                                     V
