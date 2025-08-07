import pandas as pd

# Aggregation functions in Pandas
""" Aggregation functions like sum, mean, max, min, count() => count the no of missing value int that column, std() => calculate standard deviation,
var() => variance etc. can be applied to grouped data in Pandas. """

data = {
    'Name': ['A', 'B', 'C', 'A', 'B'],
    'Marks': [90, 80, 70, 85, 75],
    'Age': [20, 21, 22, 20, 21]
}

df = pd.DataFrame(data)
# sum = df.groupby('Name')["Marks"].sum()
# print("Sum of Marks by Name:")
# print(sum)

# do more aggregation functions

agg_result = df.groupby('Name')['Marks'].agg(['sum','mean','max','min'])
print("Aggregation Result:")

print(agg_result)