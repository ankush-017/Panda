import pandas as pd  

data = {
    "Name": ["Ankush","Ankit","Rajeev","Tarun","Vijay","Prashant","Narendra","Verma","Nikita"],
    "Age": [22,25,36,27,36,45,40,28,23],
    "Salary": [45000,63000,49000,52000,61000,50000,56000,65000,69000],
    "Adress": ["XYZ","ABC","DEF","PQR","STU","BNJ","MKL","POI","ERT"]
}

df = pd.DataFrame(data)
# print(df)

# single Column return series
name = df['Name']
print(name)

# return Multiple column
mulcol = df[['Name','Salary']]
print("Multi col , Subset")
print(mulcol)