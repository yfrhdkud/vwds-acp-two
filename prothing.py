import matplotlib.pyplot as plt

data1 = {
      "Monday": 12, 
      "Tuesday":15,
      "Wednesday": 11, 
      "Thursday": 9, 
      "Friday": 1, 
      "Saturday": 9, 
      "Sunday":21
}

data2 = {
    "Monday": 17, 
    "Tuesday": 5,
    "Wednesday": 2, 
    "Thursday": 11, 
    "Friday": 1, 
    "Saturday": 8, 
    "Sunday": 29
}

days = list(data1.keys())
values1 = list(data1.values())
values2 = list(data2.values())

plt.plot(days, values1, marker='o', label='Dataset 1')
plt.plot(days, values2, marker='s', label='Dataset 2')
plt.title('Brithrate comparison of 2 months')
plt.xlabel('Day of the Week')
plt.ylabel('New Life')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()