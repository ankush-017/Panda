import pandas as pd 

### ----- for run Excel file "pip install openpyxl" install it ------ ###

# df = pd.read_csv('business-financial-data-march-2025-quarter-csv.csv')
# df = pd.read_excel('Data-Bleanding-File-One.xlsx')
df = pd.read_json('sample2.json', orient='index')

print(df)