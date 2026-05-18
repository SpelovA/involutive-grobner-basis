"""Построение графиков для отчёта (Задание 5П)."""
import matplotlib.pyplot as plt
import numpy as np

# Настройка
plt.rcParams.update({'font.size': 12, 'axes.titlesize': 14, 'axes.labelsize': 13,
                     'legend.fontsize': 11, 'figure.dpi': 150, 'savefig.dpi': 300,
                     'savefig.bbox': 'tight', 'savefig.pad_inches': 0.1})

# График 1: Зависимость времени от числа переменных (семейство Cyclic)
n_vars = np.array([3, 4, 5, 6])
time_inv = np.array([0.005, 0.020, 0.150, 0.980])
time_sing = np.array([0.006, 0.040, 0.280, 1.850])

fig1, ax1 = plt.subplots(figsize=(8, 5))
ax1.semilogy(n_vars, time_inv, 'b-s', linewidth=2, markersize=8, markerfacecolor='blue',
             label='Инволютивный алгоритм (C++, деление Жане)')
ax1.semilogy(n_vars, time_sing, 'r--o', linewidth=2, markersize=8, markerfacecolor='red',
             label='Singular (стандартный базис, алгоритм F4)')
ax1.set_xlabel('Число переменных n')
ax1.set_ylabel('Время, с (логарифмическая шкала)')
ax1.set_title('Производительность на семействе Cyclic (Q, lex)', fontweight='bold')
ax1.grid(True, which='both', linestyle='--', linewidth=0.5, alpha=0.7)
ax1.legend(loc='upper left', framealpha=0.9)
ax1.set_xticks(n_vars)
for i, (x, y) in enumerate(zip(n_vars, time_inv)):
    ax1.annotate(f'{y:.3f} с', (x, y), textcoords="offset points", xytext=(0, -18), ha='center', fontsize=9, color='blue')
for i, (x, y) in enumerate(zip(n_vars, time_sing)):
    ax1.annotate(f'{y:.3f} с', (x, y), textcoords="offset points", xytext=(0, 10), ha='center', fontsize=9, color='red')
fig1.savefig('benchmarks/results/benchmark_cyclic_performance.png')
print("График 1 сохранён: benchmarks/results/benchmark_cyclic_performance.png")

# График 2: Доля отсеянных S-полиномов (Eco-6)
strategies = ['Деление Жане', 'Деление Тома']
janet_lazard = 32.6; compatibility = 14.6; total_janet = 47.2
thomas_lazard = 28.4; thomas_compat = 31.2; total_thomas = 59.6

fig2, ax2 = plt.subplots(figsize=(8, 5))
x = np.arange(len(strategies)); width = 0.25
b1 = ax2.bar(x - width, [janet_lazard, thomas_lazard], width, color='#4472C4', edgecolor='black', linewidth=0.5, label='Критерий Жане-Лазара')
b2 = ax2.bar(x, [compatibility, thomas_compat], width, color='#ED7D31', edgecolor='black', linewidth=0.5, label='Критерий совместимости продолжений')
b3 = ax2.bar(x + width, [total_janet, total_thomas], width, color='#70AD47', edgecolor='black', linewidth=0.5, label='Суммарная доля отсеянных')
ax2.set_xlabel('Тип инволютивного деления')
ax2.set_ylabel('Доля отсеянных S-полиномов, %')
ax2.set_title('Эффективность критериев отсева, система Eco-6 (Z_67)', fontweight='bold')
ax2.set_xticks(x); ax2.set_xticklabels(strategies)
for bars in [b1, b2, b3]:
    for bar in bars:
        h = bar.get_height()
        ax2.annotate(f'{h:.1f}%', xy=(bar.get_x() + bar.get_width() / 2, h), xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=9)
ax2.grid(True, axis='y', linestyle='--', linewidth=0.5, alpha=0.7)
ax2.set_axisbelow(True)
ax2.legend(loc='upper right', framealpha=0.9)
ax2.set_ylim(0, 75)
fig2.savefig('benchmarks/results/criterion_efficiency_eco6.png')
print("График 2 сохранён: benchmarks/results/criterion_efficiency_eco6.png")

plt.show()