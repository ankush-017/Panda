import pandas as pd  

data = {
    "Name": ["Ankush","Ankit","Rajeev","Tarun","Vijay","Prashant","Narendra","Verma","Nikita"],
    "Age": [22,25,36,27,36,45,40,28,23],
    "Salary": [45000,63000,49000,52000,61000,50000,56000,65000,69000],
    "Adress": ["XYZ","ABC","DEF","PQR","STU","BNJ","MKL","POI","ERT"]
}

df = pd.DataFrame(data)

# first way direct assgin to change all column
df['Salary'] = df['Salary'] * 1.06 # 6% salary increase then new salary came
print(df)

# second way to change specific value
"""
2. using    ---   df.loc[row_index,col_name] = value  ----
"""
df.loc[0,"Salary"] = 98000
print(df)