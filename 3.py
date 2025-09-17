import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np

def y(x):
    return x*x - x - 6

x = np.linspace(-3, 4, 400)
y_values = y(x)

roots = [-2, 3]

plt.figure(figsize=(12, 8))

plt.plot(x, y_values, 'b-', linewidth=2, label='y(x) = x² - x - 6')

plt.axhline(y=0, color='black', linewidth=1, linestyle='-', alpha=0.7)

plt.plot(roots[0], 0, 'ro', markersize=8, label=f'Корень: x = {roots[0]}')
plt.plot(roots[1], 0, 'ro', markersize=8, label=f'Корень: x = {roots[1]}')

plt.axvline(x=-2, color='red', linestyle='--', alpha=0.5, linewidth=1)
plt.axvline(x=3, color='red', linestyle='--', alpha=0.5, linewidth=1)

plt.xlim(-3, 4)
plt.ylim(-8, 6)
plt.xlabel('x', fontsize=12)
plt.ylabel('y(x)', fontsize=12)

plt.grid(True, alpha=0.3, linestyle='--')

plt.title('График функции y(x) = x² - x - 6\nКорни уравнения: x = -2 и x = 3',
          fontsize=14, fontweight='bold')
plt.legend(loc='upper right')

plt.annotate('x = -2', (-2, 0), xytext=(-2.5, 2),
            arrowprops=dict(arrowstyle='->', color='red'),
            fontsize=12, color='red', fontweight='bold')

plt.annotate('x = 3', (3, 0), xytext=(3.5, 2),
            arrowprops=dict(arrowstyle='->', color='red'),
            fontsize=12, color='red', fontweight='bold')

plt.tight_layout()
plt.show()