import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
import warnings

# Отключаем предупреждения
warnings.filterwarnings('ignore')

# --- ФУНКЦИИ ИЗ ВАРИАНТА 5 ---

# 1. Интеграл I1
def f1(x):
    return 1.0 / (x**4 + 3*x**2 + 17)

# 2. Интеграл I2 (с маской для области |x|+|y| < 3)
def f2(x, y):
    mask = np.abs(x) + np.abs(y) < 3
    result = np.zeros_like(x)
    result[mask] = (x[mask] * y[mask]**2 + 1) * np.sin(x[mask])
    return result

# Функции для точного расчета (SciPy)
def f2_scipy(y, x):
    if np.abs(x) + np.abs(y) < 3:
        return (x * y**2 + 1) * np.sin(x)
    return 0.0

# Методы Монте-Карло
def mc_1d(func, a, b, n):
    x = np.random.uniform(a, b, n)
    return (b - a) * np.mean(func(x))

def mc_2d(func, x_min, x_max, y_min, y_max, n):
    x = np.random.uniform(x_min, x_max, n)
    y = np.random.uniform(y_min, y_max, n)
    area = (x_max - x_min) * (y_max - y_min)
    return area * np.mean(func(x, y))

# --- ОСНОВНАЯ ПРОГРАММА ---

if __name__ == "__main__":
    # Сетка итераций для графиков
    N_list = np.logspace(2, 6, 15, dtype=int) # От 100 до 1 000 000
    
    # 1. Считаем точные значения (эталон)
    exact_i1, _ = quad(f1, -np.inf, np.inf)
    exact_i2, _ = quad(lambda x: quad(lambda y: f2_scipy(y, x), -3, 3)[0], -3, 3)
    
    print(f"Точное значение I1: {exact_i1:.5f}")
    print(f"Точное значение I2: {exact_i2:.5f}")
    print("Идет расчет для графиков, подождите...")

    # 2. Массивы для хранения результатов
    mc_vals_i1 = []
    err_i1 = []
    mc_vals_i2 = []
    err_i2 = []

    # 3. Запускаем расчет для каждого N
    for n in N_list:
        # Для I1
        val1 = mc_1d(f1, -10, 10, n)
        mc_vals_i1.append(val1)
        err_i1.append(np.abs(val1 - exact_i1))
        
        # Для I2
        val2 = mc_2d(f2, -3, 3, -3, 3, n)
        mc_vals_i2.append(val2)
        err_i2.append(np.abs(val2 - exact_i2))

    # 4. Построение 4 графиков (2x2)
    fig, axs = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Лабораторная работа №4. Метод Монте-Карло (Вариант 5)', fontsize=14, fontweight='bold')

    # --- График 1: Сходимость I1 ---
    axs[0, 0].plot(N_list, mc_vals_i1, 'o-', color='blue', label='Метод Монте-Карло')
    axs[0, 0].axhline(exact_i1, color='red', linestyle='--', label=f'Точное ({exact_i1:.5f})')
    axs[0, 0].set_title('Сходимость интеграла I1')
    axs[0, 0].set_xlabel('Число итераций n (лог. шкала)')
    axs[0, 0].set_ylabel('Значение интеграла')
    axs[0, 0].set_xscale('log')
    axs[0, 0].grid(True, alpha=0.3)
    axs[0, 0].legend()

    # --- График 2: Точность I1 ---
    axs[0, 1].plot(N_list, err_i1, 'o-', color='crimson', label='Абсолютная ошибка |I_МК - I_точн|')
    # Теоретическая скорость O(1/sqrt(n))
    # Подбираем константу C так, чтобы линия шла красиво посередине
    C1 = err_i1[0] * np.sqrt(N_list[0]) 
    theoretical_err_1 = C1 / np.sqrt(N_list)
    
    axs[0, 1].plot(N_list, theoretical_err_1, '--', color='gray', label='Теор. скорость ~ 1/√n')
    axs[0, 1].set_title('Точность (ошибка) I1 от числа итераций n')
    axs[0, 1].set_xlabel('Число итераций n (лог. шкала)')
    axs[0, 1].set_ylabel('Абсолютная погрешность')
    axs[0, 1].set_xscale('log')
    axs[0, 1].set_yscale('log')
    axs[0, 1].grid(True, which="both", alpha=0.3)
    axs[0, 1].legend()

    # --- График 3: Сходимость I2 ---
    axs[1, 0].plot(N_list, mc_vals_i2, 'o-', color='green', label='Метод Монте-Карло')
    axs[1, 0].axhline(exact_i2, color='red', linestyle='--', label=f'Точное ({exact_i2:.5f})')
    axs[1, 0].set_title('Сходимость двойного интеграла I2')
    axs[1, 0].set_xlabel('Число итераций n (лог. шкала)')
    axs[1, 0].set_ylabel('Значение интеграла')
    axs[1, 0].set_xscale('log')
    axs[1, 0].grid(True, alpha=0.3)
    axs[1, 0].legend()

    # --- График 4: Точность I2 ---
    axs[1, 1].plot(N_list, err_i2, 'o-', color='purple', label='Абсолютная ошибка |I_МК - I_точн|')
    C2 = err_i2[0] * np.sqrt(N_list[0])
    theoretical_err_2 = C2 / np.sqrt(N_list)
    
    axs[1, 1].plot(N_list, theoretical_err_2, '--', color='gray', label='Теор. скорость ~ 1/√n')
    axs[1, 1].set_title('Точность (ошибка) I2 от числа итераций n')
    axs[1, 1].set_xlabel('Число итераций n (лог. шкала)')
    axs[1, 1].set_ylabel('Абсолютная погрешность')
    axs[1, 1].set_xscale('log')
    axs[1, 1].set_yscale('log')
    axs[1, 1].grid(True, which="both", alpha=0.3)
    axs[1, 1].legend()

    plt.tight_layout()
    plt.show()