import pandas as pd  

# In pandas, .describe() is used to get 'statistical summary' of numeric columns in a DataFrame.
"""
It returns:
=> count - Number of non-null values
=> mean - Average
=> std - Standard deviation
=> min - Minimum value
=> 25%, 50%, 75% - Percentiles
=> max - Maximum value
"""

data = {
    "Name": ["Ankush","Ankit","Rajeev","Tarun","Vijay","Prashant","Narendra","Verma","Nikita"],
    "Age": [22,25,36,27,36,45,40,28,23],
    "Salary": [45000,63000,49000,52000,61000,50000,56000,65000,69000],
    "Adress": ["XYZ","ABC","DEF","PQR","STU","BNJ","MKL","POI","ERT"]
}

df = pd.DataFrame(data)
print(df)

print("Summary of Data")
print(df.describe())


# --- Standard Deviation --- #
"""
- It tells you how far the numbers are from the mean (average).
- A low standard deviation means the values are close to the mean.
- A high standard deviation means the values are spread out over a wider range.

Formula =>  std = sqrt(summation(sqr(xi - mean))/n)
"""

# In data analysis (especially with Pandas), when you see 25%, 50%, and 75% in the output of df.describe(),
# they refer to percentiles — specifically:
"""
25% → 1st Quartile (Q1):
25% of the data points are less than or equal to this value.

50% → 2nd Quartile (Q2) = Median:
50% of the data points are less than or equal to this value.
This is the middle value of the dataset when sorted.

75% → 3rd Quartile (Q3):
75% of the data points are less than or equal to this value.
"""