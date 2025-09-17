import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

x = [1, 4, 5, 6, 7]
y = [2, 6, 3, 6, 3]

plt.figure(figsize=(8, 6))

plt.plot(x, y, 'r-.', marker='o', markersize=8, markerfacecolor='blue')

plt.xlim(0, 8)
plt.ylim(0, 7)
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.xticks(range(0, 9))
plt.yticks(range(0, 8))

plt.show()