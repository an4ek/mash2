import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np

x_red = [0, 20, 30]
y_red = [40, 0, 30]

x_blue = [0, 20, 30]
y_blue = [20, 40, 0]

plt.figure(figsize=(12, 8))

plt.plot(x_red, y_red, 'r:', linewidth=5, label='Red Line (dotted)', markersize=8)

plt.plot(x_blue, y_blue, 'b:', linewidth=3, label='Blue Line (dashed)', markersize=8)

plt.xlim(-2, 32)
plt.ylim(-2, 42)
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.xticks([0, 10, 20, 30])
plt.yticks([0, 10, 20, 30, 40])


plt.tight_layout()
plt.show()