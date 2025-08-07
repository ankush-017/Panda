import pandas as pd

# concatenation of DataFrames
data1 = {
    'Name': ['Alice', 'Bob', 'Charlie'],       
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']  
}
data2 = {
    'Name': ['David', 'Eve', 'Frank'],
    'Age': [28, 32, 29],
    'City': ['Houston', 'Phoenix', 'San Francisco']
}
df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)   
# Concatenating DataFrames vertically (stacking them on top of each other)
# by default, it concatenates along axis=0 (rows)
# ignore_index=True "resets the index in the concatenated DataFrame"
df_concat = pd.concat([df1, df2], ignore_index=True)
print("Concatenated DataFrame:")
print(df_concat)

# Concatenating DataFrames horizontally (side by side)
# This is done by specifying axis=1 
df_concat_horizontal = pd.concat([df1, df2], axis=1, ignore_index=True)
print("\nConcatenated DataFrame Horizontally:") 
print(df_concat_horizontal)