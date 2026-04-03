#Импорт модуля time для работы с задержками
import time
# Импорт необходимых модулей Selenium для работы с Chrome
from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
# Импорт webdriver-manager для автоматической установки драйвера Chrome последней версии
from webdriver_manager.chrome import ChromeDriverManager


CONFIG = {
    'base_url': 'https://demoqa.com/checkbox',
    'window_size': (1920, 1080),
}


LOCATORS = {
    'check_box': (
        By.XPATH,
        "//span[@class='rc-tree-checkbox' and @aria-label='Select Home']"
    ),
    'result': (
        By.XPATH,
        "//div[@id='result']"
    )
}


def get_options(): # Опции драйвера с отключенными разрешениями и уведомлениями
    options = webdriver.ChromeOptions()
    # Не открывать браузер (режим headless)
    options.add_argument("--headless")
    options.add_experimental_option("excludeSwitches", ['enable-automation'])
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting_values.geolocation": 2,
        "profile.default_content_setting_values.media_stream": 2,
        "translate": {"enabled": False},
    }
    options.add_experimental_option("prefs", prefs)
    return options


def select_check_box(driver, locator, result):
    # Получение чек-бокса по локатору
    check_box = driver.find_element(*locator)
    # Нажатие на чек-бокс
    check_box.click()
    time.sleep(1) #Задержка

    #Проверка состояния чек-бокса
    check_selected_state(driver, check_box, result)


def check_selected_state(driver, check_box, result):
    # Проверка что чек-бокс нажат
    assert check_box.get_attribute("aria-checked") == "true", 'Чек-бокс не выбран'

    # Проверка вывода сообщения о выбранных элементах
    try:
        driver.find_element(*result)
    except NoSuchElementException:
         print('Сообщение должно быть выведено')


def main(): # Основная программа
    driver = None
    try:
        # Получение web драйвера браузера Chrome
        driver = webdriver.Chrome(
            options=get_options(),
            service=ChromeService(ChromeDriverManager().install())
        )
        # Переход на указанную страницу в браузере
        driver.get(CONFIG.get('base_url'))
        # Установка размера окна браузера в разрешение 1920x1080 (FHD)
        driver.set_window_size(*CONFIG.get('window_size'))
        print("Сайт открыт\n")

        # Нажатие на чек-бокс
        select_check_box(driver, LOCATORS.get('check_box'), LOCATORS.get('result'))
        print("Чек-бокс нажат")
    finally:
        if driver:
            time.sleep(1) #Задержка
            driver.quit() # Закрытие браузера
            print("\nСайт закрыт")
        else:
            print("Драйвер отсутсвует")


if __name__ == '__main__':
    main()