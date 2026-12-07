import random
import pandas as pd
from faker import Faker

fake = Faker()
products = ['Laptop', 'Phone', 'Monitor', 'Tablet', 'Server', 'Mouse', 'Keyboard']
regions = ['US', 'EU', 'MENA', 'Asia']

data = []
for i in range(100000):
    qty = random.randint(1, 100)
    price = random.randint(100, 5000)
    data.append([fake.date_this_year(), random.choice(products), random.choice(regions), qty, price, qty * price])

df = pd.DataFrame(data, columns=['Date','Product','Region','Quantity','Price','Total'])
df.to_csv('big_sales_100k.csv', index=False)
print("100k rows generated!")
