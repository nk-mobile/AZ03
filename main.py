import numpy as np
import matplotlib.pyplot as plt

# --- Задание 1: Гистограмма для нормально распределённых данных ---

# Параметры нормального распределения
mean = 0           # Среднее значение
std_dev = 1        # Стандартное отклонение
num_samples = 1000 # Количество образцов

# Генерация случайных чисел, распределённых по нормальному распределению
data = np.random.normal(mean, std_dev, num_samples)

# Построение гистограммы
plt.figure(figsize=(10, 6))
plt.hist(data, bins=30, color='skyblue', edgecolor='black', alpha=0.7)
plt.title('Гистограмма нормально распределённых данных')
plt.xlabel('Значение')
plt.ylabel('Частота')
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()

# --- Задание 2: Диаграмма рассеяния для двух случайных наборов данных ---

# Генерация двух наборов случайных данных (равномерное распределение от 0 до 1)
x = np.random.rand(100)  # 100 точек для оси X
y = np.random.rand(100)  # 100 точек для оси Y

# Построение диаграммы рассеяния
plt.figure(figsize=(8, 6))
plt.scatter(x, y, color='purple', alpha=0.7)
plt.title('Диаграмма рассеяния двух случайных наборов данных')
plt.xlabel('X значения')
plt.ylabel('Y значения')
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()