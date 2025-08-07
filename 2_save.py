import pandas as pd 

data = {
    "Name": ["Ankush","Sahil","Tarun"],
    "Phone": [6203056174,8076131983,7827225109],
    "Adress": ["XYZ","ABC","PQR"]
}

df = pd.DataFrame(data)
# df1 = pd.Series(data)

# print(df1)
print(df) 
### save File ###
df.to_csv('Output.csv', index=False)
df.to_excel('Output.xlsx', index=False)
df.to_json('Output.json', index=False)