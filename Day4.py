with open('data.txt', 'w') as file:
    file.write('hello, this is Day 4 of MLOps!\n')

    with open('data.txt','r') as file:
        content = file.read()
        print('File Content:', content)

import csv


data = [
    ['Name', 'Age', 'City'],
    ['Alice', 30, 'New York'],
    ['Bob', 25, 'London'],
    ['Charlie', 35, 'Paris']
]

with open('users.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(data)


with open('users.csv', 'r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)