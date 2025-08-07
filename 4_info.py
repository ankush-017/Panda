import pandas as pd 

# The .info() method is used to get a concise summary of a Pandas DataFrame. It gives you a quick overview of the structure and 
# metadata of your data, including:

"""
What .info() shows ?

- Number of entries (rows), (columns)
- Index range
- Column names and data types
- Number of non-null values per column
- Memory usage
"""

df = pd.read_excel('Data-Bleanding-File-One.xlsx')
print('The Information of Excel file')

print(df.info())