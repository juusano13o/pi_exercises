import pandas as pd
import numpy as np

"""
Date, Price, Vol
"""

data = {'Date': [1, 1, 2, 2, 3, 3, 4, 4],
        'Price': ['A', 'B', 'A', 'C', 'B', 'A', 'D', 'C'],
        'Value': [10, 20, 15, 25, 30, 12, 35, 28]}

# df = pd.read_csv('')
df = pd.DataFrame(data)

# a
unique_date = df['Date'].value_counts()
print('Stock count by date: {}'.format(unique_date))

# b
dates = df['Date'].unique()
for d in dates:
  print("avg price matched in day {} is {}".format(d, df[df['Date'] == d]['Price'].max()))