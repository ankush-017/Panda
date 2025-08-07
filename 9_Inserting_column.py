import pandas as pd  

data = {
    "Name": ["Ankush","Ankit","Rajeev","Tarun","Vijay","Prashant","Narendra","Verma","Nikita"],
    "Age": [22,25,36,27,36,45,40,28,23],
    "Salary": [45000,63000,49000,52000,61000,50000,56000,65000,69000],
    "Adress": ["XYZ","ABC","DEF","PQR","STU","BNJ","MKL","POI","ERT"]
}

df = pd.DataFrame(data)

# --- Inserting Column => are done through 2 ways --- #
"""
1.  Using insert()
df.insert(loc,col_name,value)
"""

df.insert(0,"Employee_id",[1,2,3,4,5,6,7,8,9])
print(df)

"""
2.  Using Bracket Notation
df["new col"] = [value]
"""

df["Increament"] = df["Salary"]*0.05
print(df)