import pandas as pd

# Sample Data
df = pd.DataFrame({
    'Department': ['Tech', 'Tech', 'HR', 'HR', 'Sales'],
    'Employee': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Salary': [100000, 110000, 60000, 65000, 80000]
})

# Group by 'Department' and calculate the mean 'Salary'
avg_salary = df.groupby('Department')['Salary'].mean()
print(df)
#print(avg_salary)