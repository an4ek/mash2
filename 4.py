import matplotlib
matplotlib.use('TkAgg')
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    arg_tan = 1 / (1 + np.sin(x) ** 2)
    base = 1 + np.tan(arg_tan)
    log_arg = x ** 2 + 1
    log_value = np.log(log_arg) / np.log(base)
    exp_factor = np.exp(-np.abs(x) / 10)

    return log_value * exp_factor


x = np.linspace(-10, 10, 1000)

y = f(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y, label=r'$f(x)$', color='blue', linewidth=2)

plt.xlabel('x')
plt.ylabel('f(x)')
plt.title(r'График функции $f(x) = \log_{1+\tan\left(\frac{1}{1+\sin^2(x)}\right)}(x^2+1)\cdot\exp\left(-\frac{|x|}{10}\right)$')
plt.grid(True, alpha=0.3)
plt.legend()
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)

plt.tight_layout()
plt.savefig("4.png", dpi=150, bbox_inches='tight')
plt.show()