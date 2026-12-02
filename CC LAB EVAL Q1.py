import numpy as np
import pandas as pd

# a. 

data = {
    "Employee": ["Amit", "Neha", "Raj", "Priya", "Karan"],
    "Department": ["IT", "HR", "IT", "Sales", "HR"],
    "Salary": [55000, 48000, 72000, 60000, 65000],
    "Experience": [4, 6, 9, 5, 12],
}

df = pd.DataFrame(data)

print("a. Employee DataFrame")
print(df)
print("\nShape of DataFrame:", df.shape)
print("\nNumerical Descriptive Statistics:")
print(df.describe())

# b. 

average_salary = np.mean(df["Salary"].to_numpy())

print("\nb. Average Salary (using NumPy):", average_salary)

# c. 

df["Bonus"] = df["Salary"] * 0.10

print("\nc. DataFrame with Bonus column (10% of Salary):")
print(df)

# d. 

experienced = df[df["Experience"] > 5]

print("\nd. Employees with more than 5 years of experience:")
print(experienced)

# e. 

def third_highest_salary(dataframe):
    """Return the row of the employee with the third highest salary."""
    sorted_df = dataframe.sort_values(by="Salary", ascending=False)
    return sorted_df.iloc[2]


print("\ne. Employee receiving the third highest salary:")
print(third_highest_salary(df))
