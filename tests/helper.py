import logging

from faker import Faker
import names

#Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

faker = Faker()

def generate_registration_data(): #Генерирует случайные данные для регистрации (email и пароль)
    try:
        email = faker.email()
        password = faker.password(
            length=6,
            special_chars=True,
            digits=True,
            upper_case=True,
            lower_case=True
        )
        logger.info(f"Сгенерированы данные для регистрации: email={email}")
        return email, password
    except Exception as e:
        logger.error(f"Ошибка генерации данных для регистрации: {e}")
        return None, None

def generate_random_name(): #Генерирует случайное имя
    try:
        name = names.get_first_name()
        logger.info(f"Сгенерировано случайное имя: {name}")
        return name
    except Exception as e:
        logger.error(f"Ошибка генерации случайного имени: {e}")
        return "DefaultName"
