import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 6))

x = [0, 10, 20, 30, 40, 50]
y = [0, 32, 64, 96, 128, 160]

ax.plot(x, y, 'b-', linewidth=2)

ax.set_xlim(0, 50)
ax.set_ylim(0, 160)
ax.set_xlabel('x-axis')
ax.set_ylabel('y-axis')
ax.set_xticks(x)
ax.set_yticks([0, 20, 40, 60, 80, 100, 120, 140, 160])
ax.grid(True, alpha=0.3)

plt.savefig('1.1.png')
plt.close()