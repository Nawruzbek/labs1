import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# Настройка seed для воспроизводимости результатов
np.random.seed(42)

# Параметры из задания (Вариант 1)
N_SAMPLES = 1000
ALPHA = 0.05  # Уровень значимости

# --- 1. Биномиальное распределение Bi(m, p) ---
m_binom = 6
p_binom = 0.3333333

# --- 2. Отрицательное биномиальное распределение Bi(r, p) ---
r_neg_binom = 4
p_neg_binom = 0.2

def analyze_distribution(name, data, dist_name, dist_params):
    print(f"\n{'='*50}")
    print(f"Анализ распределения: {name}")
    print(f"{'='*50}")

    # --- Пункт 2: Несмещенные оценки ---
    sample_mean = np.mean(data)
    sample_var = np.var(data, ddof=1)
    
    if dist_name == 'binom':
        dist = stats.binom(m_binom, p_binom)
    elif dist_name == 'nbinom':
        dist = stats.nbinom(r_neg_binom, p_neg_binom)
        
    true_mean = dist.mean()
    true_var = dist.var()

    print(f"Мат. ожидание (Выборочное): {sample_mean:.4f}")
    print(f"Мат. ожидание (Истинное):   {true_mean:.4f}")
    print(f"Разница:                    {abs(sample_mean - true_mean):.4f}")
    print(f"-"*30)
    print(f"Дисперсия (Выборочная):     {sample_var:.4f}")
    print(f"Дисперсия (Истинная):       {true_var:.4f}")
    print(f"Разница:                    {abs(sample_var - true_var):.4f}")

    # --- Пункт 3 и 4: Критерий Пирсона ---
    vals = np.unique(data)
    obs = np.array([np.sum(data == v) for v in vals])
    exp_probs = dist.pmf(vals)
    exp = exp_probs * len(data)
    
    new_obs = []
    new_exp = []
    curr_obs = 0
    curr_exp = 0
    
    for o, e in zip(obs, exp):
        curr_obs += o
        curr_exp += e
        if curr_exp >= 5:
            new_obs.append(curr_obs)
            new_exp.append(curr_exp)
            curr_obs = 0
            curr_exp = 0
            
    if curr_exp > 0:
        if len(new_exp) > 0:
            new_obs[-1] += curr_obs
            new_exp[-1] += curr_exp
        else:
            new_obs.append(curr_obs)
            new_exp.append(curr_exp)
            
    new_obs = np.array(new_obs)
    new_exp = np.array(new_exp)
    
    new_exp = new_exp * (np.sum(new_obs) / np.sum(new_exp))
    
    df = len(new_obs) - 1
    chi2_stat = np.sum((new_obs - new_exp)**2 / new_exp)
    critical_value = stats.chi2.ppf(1 - ALPHA, df)
    p_value = 1 - stats.chi2.cdf(chi2_stat, df)
    
    print(f"\n--- Критерий Пирсона (Хи-квадрат) ---")
    print(f"Статистика Хи-квадрат: {chi2_stat:.4f}")
    print(f"Степеней свободы (df): {df}")
    print(f"Критическое значение:  {critical_value:.4f}")
    print(f"P-value:               {p_value:.4f}")
    
    if chi2_stat < critical_value:
        print("Вердикт: НЕ отвергаем гипотезу (данные соответствуют распределению).")
    else:
        print("Вердикт: Отвергаем гипотезу (данные НЕ соответствуют распределению).")
        
    # --- Проверка ошибки I рода ---
    print(f"\n--- Проверка ошибки I рода (1000 экспериментов) ---")
    reject_count = 0
    for _ in range(1000):
        sample = dist.rvs(size=N_SAMPLES)
        vals_s, counts_s = np.unique(sample, return_counts=True)
        exp_s = dist.pmf(vals_s) * len(sample)
        
        mask = exp_s >= 5
        if np.sum(mask) > 1:
            exp_s_masked = exp_s[mask] * (np.sum(counts_s[mask]) / np.sum(exp_s[mask]))
            chi2_s, _ = stats.chisquare(counts_s[mask], exp_s_masked)
            df_s = np.sum(mask) - 1
            crit_s = stats.chi2.ppf(1 - ALPHA, df_s)
            if chi2_s > crit_s:
                reject_count += 1
                
    print(f"Доля отвержений гипотезы (ошибка I рода): {reject_count / 1000:.4f}")
    print(f"Ожидаемое значение: {ALPHA}")
    print("(Должно быть близко к 0.05)")

    # ==========================================
    # БЛОК ПОСТРОЕНИЯ ГРАФИКОВ (ДОБАВЛЕН)
    # ==========================================
    plt.figure(figsize=(10, 6))
    
    # Строим гистограмму эмпирических частот
    # bins задаем так, чтобы столбики были по центру целых чисел
    bins = np.arange(data.min() - 0.5, data.max() + 1.5, 1)
    plt.hist(data, bins=bins, density=True, alpha=0.6, color='skyblue', edgecolor='black', label='Эмпирические частоты (выборка)')
    
    # Строим теоретическую вероятность
    x_vals = np.arange(0, data.max() + 1)
    y_vals = dist.pmf(x_vals)
    plt.plot(x_vals, y_vals, 'ro-', linewidth=2, markersize=6, label='Теоретическая вероятность')
    
    plt.title(f'Гистограмма и теоретическое распределение: {name}')
    plt.xlabel('Значение случайной величины')
    plt.ylabel('Плотность / Вероятность')
    plt.xticks(x_vals)
    plt.legend()
    plt.grid(axis='y', alpha=0.5)
    
    # Показываем график
    plt.show()


# --- Запуск ---
print("Генерация данных и расчеты... (закройте окно с графиком, чтобы перейти к следующему)")

binom_data = np.random.binomial(m_binom, p_binom, N_SAMPLES)
analyze_distribution(
    name="Биномиальное Bi(6, 0.3333333)",
    data=binom_data,
    dist_name='binom',
    dist_params={'n': m_binom, 'p': p_binom}
)

neg_binom_data = np.random.negative_binomial(r_neg_binom, p_neg_binom, N_SAMPLES)
analyze_distribution(
    name="Отрицательное биномиальное Bi(4, 0.2)",
    data=neg_binom_data,
    dist_name='nbinom',
    dist_params={'r': r_neg_binom, 'p': p_neg_binom}
)

print("\nГотово. Все расчеты выполнены, графики построены.")