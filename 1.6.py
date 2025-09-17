import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime

stock_data = {
    '2016-10-03': 772.5,
    '2016-10-04': 776.4,
    '2016-10-05': 776.47,
    '2016-10-06': 776.87,
    '2016-10-07': 775.07
}

dates = list(stock_data.keys())
values = list(stock_data.values())

date_objs = [datetime.strptime(d, '%Y-%m-%d') for d in dates]

plt.figure(figsize=(10, 6))

plt.plot(date_objs, values, 'ro-', linewidth=1, markersize=6, markerfacecolor='red', markeredgecolor='darkred')

plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
plt.gca().xaxis.set_major_locator(mdates.DayLocator())

plt.title('Closing stock value of Alphabet Inc.',
          fontsize=12, fontweight='bold')
plt.xlabel('Date', fontsize=10)
plt.ylabel('Closing Value', fontsize=10)

plt.xlim(date_objs[0], date_objs[-1])
plt.ylim(772.5, 777.0)

plt.yticks([772.5, 773.0, 773.5, 774.0, 774.5, 775.0, 775.5, 776.0, 776.5, 777.0])

plt.xticks(date_objs)

plt.grid(True, alpha=0.7, color='red', linestyle='-', linewidth=0.5)
plt.minorticks_on()
plt.grid(True, which='minor', alpha=0.3, color='black', linestyle=':', linewidth=1)

plt.xticks(rotation=0, ha='center')

plt.tight_layout()
plt.show()