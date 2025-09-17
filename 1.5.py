import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

# Синие звездочки
x_blue = [2, 3, 5, 6, 8]
y_blue = [1, 5, 10, 17, 21]

# Красные точки
x_red = [3, 4, 6, 7, 9]
y_red = [2, 6, 11, 21, 22]

plt.figure(figsize=(10, 8))

plt.scatter(x_blue, y_blue, marker='*', s=80, color='blue', label='Blue stars')

plt.scatter(x_red, y_red, marker='o', s=80, color='red', label='Red dots')

plt.xlim(0, 10)
plt.ylim(0, 30)
plt.xlabel('x-axis')
plt.ylabel('y-axis')

plt.xticks([0, 2, 4, 6, 8, 10])
plt.yticks([0, 5, 10, 15, 20, 25, 30])

plt.tight_layout()
plt.show()