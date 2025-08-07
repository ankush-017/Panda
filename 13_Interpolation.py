import pandas as pd;

"""
Interpolation is a method used to estimate unknown values that fall within the range of a known set of data points.
interpolate()

- preserve data integrity
- smooth trends
- avoid data loss
"""
data = {
    "name": ['Ankush',"Ankit","Arun","pyal","ansh"],
    "Salary": [10,None,30,None,40]
}

df = pd.DataFrame(data)
print("Before Interpolation: ")
print(df)
print("After interpolation")
df["Salary"].interpolate(method="linear",inplace=True)
print(df)

"""
 Advantages:
"""
# Easy to use – Just one line of code to fill missing values.
# Saves time – Automatically handles missing data without loops.
# Multiple methods – You can choose 'linear', 'time', 'polynomial', etc.
# Works well with time series – Great when your data has timestamps.
# Keeps data format – Doesn’t change the structure of your DataFrame.
# Smarter than fillna – Fills values based on trends, not just copying nearby values.
# Flexible – You can control the direction and limit of filling.

"""
Disadvantages:
"""
# Can create wrong values – May guess incorrectly if data has sudden changes.
# Only works within known data – Can’t predict values before or after your data.
# Bad for big gaps – Interpolated values may be very inaccurate in long missing sections.
# Complex methods can overfit – Higher methods like 'polynomial' may create wavy or weird trends.
# Needs sorted data for some methods – Especially with time-based interpolation.
# Not for text or categories – Works only with numbers, not strings or labels.

"""
An example of the linear interpolation formula:
"""
# | x | y   |
# | - | --- |
# | 1 | 10  |
# | 2 | NaN |
# | 3 | 30  |

# From the table:
# x1 = 1, y1 = 10
# x2 = 3, y2 = 30
# To find the value(y) at x = 2:

# y = y₁ + ((x - x₁) / (x₂ - x₁)) * (y₂ - y₁)
