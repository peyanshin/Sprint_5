from faker import Faker
import names

faker = Faker()

def generate_registration_data():
    try:
        email = faker.email()
        password = faker.password(
            length=6,
            special_chars=True,
            digits=True,
            upper_case=True,
            lower_case=True
        )
        return email, password
    except Exception as e:
        print(f"Ошибка генерации данных: {e}")
        return None, None

def generate_random_name():
    try:
        return names.get_first_name()
    except Exception as e:
        print(f"Ошибка генерации имени: {e}")
        return "DefaultName"