import pandas as pd

"""Merging in pandas is used to combine two DataFrames based on a common column or key, similar to SQL joins.Merging in pandas 
is used to combine two DataFrames based on a common column or key, similar to SQL joins."""

data1 = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}
data2 = {
    'Name': ['Alice', 'Bob', 'David'],      # David is not in data1
    'Salary': [70000, 80000, 60000],
    'Department': ['HR', 'Finance', 'IT']
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

#1.  Merging DataFrames on 'Name' column using inner join (default)
# Inner join includes only the records that have matching values in both DataFrames
# In this case, 'Alice' and 'Bob' will be included, while 'Charlie' and 'David' will be excluded
merged_inner = pd.merge(df1, df2, on='Name', how='inner')
print("Inner Join:")
print(merged_inner)

#2.  Merging DataFrames on 'Name' column using left join
# Left join includes all records from the left DataFrame, filling in NaN for missing matches
# In this case, 'David' from df2 will not be included since it has no match in df1
merged_left = pd.merge(df1, df2, on='Name', how='left')
print("\n \nLeft Join:")
print(merged_left)

#3.  Merging DataFrames on 'Name' column using right join
# Right join includes all records from the right DataFrame, filling in NaN for missing matches
# In this case, 'David' from df2 will be included with NaN for Age
merged_right = pd.merge(df1, df2, on='Name', how='right')   
print("\n \nRight Join:")
print(merged_right)

#4.  Merging DataFrames on 'Name' column using outer join
# Outer join includes all records from both DataFrames, filling in NaN for missing matches
# In this case, 'David' from df2 will be included with NaN for Age
merged_outer = pd.merge(df1, df2, on='Name', how='outer')       
print("\n \nOuter Join:")
print(merged_outer)

#5.  Merging DataFrames on 'Name' column using cross join
# Cross join creates a Cartesian product of both DataFrames, resulting in all combinations of rows
# merged_cross = pd.merge(df1, df2, on='Name', how='cross')
# print("\n \nCross Join:")   
# print(merged_cross)
# Note: Cross join is not commonly used and can result in a large DataFrame if both DataFrames are large.