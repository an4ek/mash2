import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

languages = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
popularity = [22, 17, 9, 8, 7.5, 6.5]

plt.figure(figsize=(10, 8))
bars = plt.bar(range(len(languages)), popularity, color='blue')

plt.xlabel('Languages')
plt.ylabel('Popularity')
plt.title('Popularity of Programming Language\nWorldwide, Oct 2017 compared to a year ago')
plt.xticks(range(len(languages)), languages)

plt.margins(x=0)

plt.grid(True, which='major', linestyle='-', linewidth=1, color='red', alpha=0.8)
plt.grid(True, which='minor', linestyle=':', linewidth=1, color='gray', alpha=0.5)
plt.minorticks_on()
plt.grid(True, alpha=0.3)
plt.ylim(0, 25)
plt.tight_layout()
plt.show()