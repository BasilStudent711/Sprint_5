import random
import string


def generate_email():
    """Генерирует уникальный email в формате имя_фамилия_когорта_3цифры@домен"""
    random_digits = random.randint(100, 999)
    return f"nikita_toller_15_{random_digits}@yandex.ru"


def generate_password(length=6):
    """Генерирует случайный пароль заданной длины (по умолчанию 6 символов)"""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))