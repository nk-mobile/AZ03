# Импортируем необходимые модули
import time
import csv
import matplotlib.pyplot as plt
import numpy as np
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

# Настройки Chrome
options = Options()
# options.add_argument("--headless")  # Уберите, если хотите видеть браузер
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

# Инициализируем драйвер
driver = webdriver.Chrome(options=options)

# Установим таймаут загрузки страницы
driver.set_page_load_timeout(30)

# URL сайта
url = "https://divan.ru/category/svet"

try:
    # Открываем веб-страницу
    driver.get(url)
except TimeoutException:
    print("Страница не загрузилась за отведённое время.")
    driver.quit()
    exit()

# Явное ожидание загрузки элементов
wait = WebDriverWait(driver, 10)

try:
    # Ждём появления элементов
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, '_Ud0k')))
except TimeoutException:
    print("Элементы не найдены за отведённое время.")
    driver.quit()
    exit()

# Получаем список элементов
divans = driver.find_elements(By.CLASS_NAME, '_Ud0k')

# Ограничиваем количество обрабатываемых элементов
limit = 20
divans_limited = divans[:limit]

print(f"Найдено {len(divans)} элементов. Будет обработано {len(divans_limited)}")

# Список для сохранения данных
parsed_data = []
prices_list = []  # Для хранения цен в числовом формате

for index, divan in enumerate(divans_limited):
    try:
        # Название
        name_element = divan.find_element(By.CLASS_NAME, "ProductName")
        name = name_element.text

        # Цена (без URL)
        price_element = divan.find_element(By.CSS_SELECTOR, 'meta[itemprop="price"]')
        price = price_element.get_attribute("content")

        # Преобразуем цену в число
        price_numeric = float(price)
        prices_list.append(price_numeric)

        parsed_data.append([name, price])
        print(f"[{index + 1}/{len(divans_limited)}] Обработано: {name} - {price} руб.")
    except Exception as e:
        print(f"[{index + 1}] Ошибка при парсинге элемента:", e)
        continue

# Закрываем браузер
driver.quit()

# Сохраняем в CSV (без URL)
with open("svet1.csv", 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Название', 'Цена'])
    writer.writerows(parsed_data)

print("Парсинг завершён. Данные сохранены в svet1.csv")

# Обработка данных: находим среднюю цену
if prices_list:
    average_price = sum(prices_list) / len(prices_list)
    print(f"\nСредняя цена: {average_price:.2f} руб.")
    print(f"Минимальная цена: {min(prices_list):.2f} руб.")
    print(f"Максимальная цена: {max(prices_list):.2f} руб.")

    # Создаем гистограмму цен
    plt.figure(figsize=(12, 6))

    # Строим гистограмму
    plt.hist(prices_list, bins=15, color='skyblue', edgecolor='black', alpha=0.7)
    plt.title('Распределение цен на светильники')
    plt.xlabel('Цена (руб.)')
    plt.ylabel('Количество товаров')
    plt.grid(True, alpha=0.3)

    # Добавляем вертикальную линию для средней цены
    plt.axvline(average_price, color='red', linestyle='--', linewidth=2,
                label=f'Средняя цена: {average_price:.2f} руб.')
    plt.legend()

    # Показываем гистограмму
    plt.tight_layout()
    plt.show()

    # Также сохраняем гистограмму в файл
    plt.savefig('prices_histogram.png', dpi=300, bbox_inches='tight')
    print("Гистограмма сохранена в файл prices_histogram.png")

else:
    print("Не удалось получить данные о ценах для анализа")