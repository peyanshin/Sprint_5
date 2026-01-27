Проект содержит следующие тесты:

1. test_registration.py - тесты на проверку возможности зарегистрироваться
   1.1 test_success_registration - Проверка регистрации с корректными данными
   1.2 test_wrong_password_registration(self, driver, registered_user) - Проверка регистрации с неправильным паролем (5 символов)
   
2. test_login.py - тесты на проверку входавличный кабинет
   2.1 test_success_login_from_private_button(self, driver) - Вход через кнопку Личный кабинет
   2.2 test_success_login_from_enter_button(self, driver) - Вход через кнопку Войти в аккаунт
   2.3 test_success_login_from_registration_button(self, driver) - Вход через форму регистрации
   2.4 test_success_login_from_recovery_button(self, driver) - Вход через форму Восстановить пароль
   
3. test_enter.py - тесты на проверку переходов по сайту
   3.1 test_success_enter_profile_from_main_page(self, driver) - Переход через кнопку Личный кабинет
   3.2 test_success_enter_designer_from_profile(self, driver) - Вход в Конструктор из Личного кабинета

4. test_section.py - тесты на проверку переходов по конструктору заказов сайта
   4.1 test_sauce_sections(self, driver) - Переход к разделу Соусы
   4.2 test_filling_sections(self, driver) - Переход к разделу Начинки
   4.3 test_bread_sections(self, driver) - Переход к разделу Булки
