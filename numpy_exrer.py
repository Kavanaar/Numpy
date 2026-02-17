import numpy as np
import csv
import matplotlib.pyplot as plt

marks_list = []

with open(r'C:\Users\kavan\Downloads\marksheet.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        marks_list.append([int(value) for value in row[5:]])

array = np.array(marks_list[:10])
print(array.shape)
print(array.dtype)

print(np.mean(array, axis=1))
avrg_sub = np.mean(array, axis=0)
print(np.max(avrg_sub))

x = ['subject_1', 'subject_2', 'subject_3', 'subject_4']

plt.bar(x, avrg_sub)

plt.xlabel("Subject Number")
plt.ylabel("Average Marks")
plt.title("Average Marks per Subject")

plt.show()