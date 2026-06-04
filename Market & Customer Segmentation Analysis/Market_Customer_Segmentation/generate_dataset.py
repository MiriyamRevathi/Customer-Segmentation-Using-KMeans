import pandas as pd
import random

names = [
    'Aarav','Ananya','Vivaan','Diya','Aditya','Ishita','Krishna','Saanvi',
    'Arjun','Meera','Riya','Rohan','Mira','Karan','Pooja','Neha','Kabir','Isha',
    'Ayaan','Tara','Yash','Nisha','Dev','Rekha','Sameer','Avantika',
    'Nikhil','Sneha','Arnav','Shreya','Rahul','Nidhi','Kunal','Mitali',
    'Suhana','Amit','Ira','Siddharth','Lavanya','Ved','Sitara'
]
genders = ['Male', 'Female']
rows = []
for i in range(1, 201):
    name = random.choice(names) + ' ' + random.choice([
        'Kumar', 'Sharma', 'Patel', 'Reddy', 'Gupta', 'Singh', 'Mehta', 'Desai', 'Joshi', 'Chopra'
    ])
    gender = random.choice(genders)
    age = random.randint(18, 60)
    income = random.randint(150000, 2000000)
    score = random.randint(1, 100)
    rows.append({
        'CustomerID': f'C{i:03d}',
        'CustomerName': name,
        'Gender': gender,
        'Age': age,
        'AnnualIncome': income,
        'SpendingScore': score
    })

import os

os.makedirs('data', exist_ok=True)
pd.DataFrame(rows).to_csv('data/customers.csv', index=False)
print('Created data/customers.csv with', len(rows), 'records')
