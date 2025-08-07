import pandas as pd  

# filter Rows
data = {
    "Name": ["Ankush","Ankit","Rajeev","Tarun","Vijay","Prashant","Narendra","Verma","Nikita"],
    "Age": [22,25,36,27,36,45,40,28,23],
    "Salary": [45000,63000,49000,52000,61000,50000,56000,65000,69000],
    "Adress": ["XYZ","ABC","DEF","PQR","STU","BNJ","MKL","POI","ERT"]
}

df = pd.DataFrame(data)

# filter salary>50000 & age>30
filter_and = df[(df['Salary']>50000) & (df['Age']>30)]
print(filter_and)

# filter salary>50000 or age>30
filter_or = df[(df['Salary']>50000) | (df['Age']>30)]
print(filter_or)