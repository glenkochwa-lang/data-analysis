import pandas as pd
df =pd.read_csv("customer_data.csv")
#print(df)
#print(df.info())
X = df[["Age", "Salary"]]
y = df["Purchased"]
#print(y.info())
print(len(X) == len(y))