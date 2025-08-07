import pandas as pd;

# uses sort by column using "sort_values()" method
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Bob', 'Alice'],
    'Marks': [85, 70, 95, 88, 90],
    'Age': [20, 21, 22, 20, 22]
}

df = pd.DataFrame(data)
print("Before Sorting:")
print(df)

# Sort by Name  => by default ascending=True
df.sort_values(by='Name', inplace=True, ascending=True)
print("\nAfter Sorting by Name:")
print(df)

""" For multiple columns, you can pass a list to 'by' for sorting """
# Sort by Name and Marks => first by Name ascending order, then by Marks in descending order
df.sort_values(by=['Name', 'Marks'], inplace=True, ascending=[True, False])
print("\nAfter Sorting by Name and Marks:")
print(df)