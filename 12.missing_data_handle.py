import pandas as pd  

data = {
    "Name": ["Ankush",None,"Rajeev","Tarun","Vijay","Prashant","Narendra","Verma","Nikita"],
    "Age": [22,25,36,27,36,45,40,28,23],
    "Salary": [None,63000,49000,52000,61000,50000,56000,65000,69000],
    "Adress": ["XYZ","ABC","DEF","PQR","STU","BNJ","MKL","POI","ERT"]
}

df = pd.DataFrame(data)

"""
df.isnull()
=> where 'True' means missing value 
"""

null = df.isnull()
# print(null)

"""
.isnull.sum() give no of null value in a column
"""
print(df.isnull().sum())


"""
Handle missing value
1. Drop the column/row 
=> if .dropna(axis = 1,inplace=True)  remove column
by default axis = 0 that means remove row where nune is present
"""
# df.dropna(inplace=True)
# print(df)


"""
2. Fill that none value
"""
# Fill all NaNs with a single value
# df.fillna(0,inplace=True)

df['Salary'].fillna(50000,inplace=True)
print(df)