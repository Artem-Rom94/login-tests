import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    """Фикстура: создаёт браузер перед тестом и закрывает после."""
    options = Options()
    options.add_argument("--headless")      # невидимый режим
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)              # ждём появления элементов
    yield driver
    driver.quit()


def test_successful_login(driver):
    """Тест 1: Успешный вход с правильным логином и паролем."""
    driver.get("https://the-internet.herokuapp.com/login")

    # Находим поля и кнопку
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

    # Вводим данные
    username_field.send_keys("tomsmith")
    password_field.send_keys("SuperSecretPassword!")
    login_button.click()

    # Проверяем: появилось сообщение об успехе
    success_message = driver.find_element(By.CSS_SELECTOR, ".flash.success")
    assert "You logged into a secure area!" in success_message.text


def test_unsuccessful_login(driver):
    """Тест 2: Неуспешный вход с неверным паролем."""
    driver.get("https://the-internet.herokuapp.com/login")

    # Находим поля и кнопку
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

    # Вводим НЕПРАВИЛЬНЫЕ данные
    username_field.send_keys("tomsmith")
    password_field.send_keys("WrongPassword!")
    login_button.click()

    # Проверяем: появилось сообщение об ошибке
    error_message = driver.find_element(By.CSS_SELECTOR, ".flash.error")
    assert "Your password is invalid!" in error_message.text