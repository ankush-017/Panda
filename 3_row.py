# In Pandas, .head() and .tail() are methods used to quickly view the first few or last few rows of a DataFrame.

import pandas as pd 

df = pd.read_csv('business-financial-data-march-2025-quarter-csv.csv')

# fr = df.head() # give by default 5 first Rows
fr = df.head(10)

print("First 10 row of csv")
print(fr)

# lr = df.tail()  # by default 5 last rows
lr = df.tail(10)

print("Last 10 Rows of csv")
print(lr)