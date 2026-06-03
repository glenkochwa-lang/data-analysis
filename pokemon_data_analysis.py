
import pandas as pd
df = pd.read_csv("C:/Users/glenk/Desktop/pikamon.csv",index_col=["Name"])
#print(df["Name"].to_string())
#print(df[["Name","Legendary"]].to_string())
#print(df.loc["Pikachu"])
#filtering
filter_speed = df[df["Speed"] > 50]
filter_attack = df[df["Attack"] >60]
#print(filter_speed)
#print(filter_attack.to_string())
#Aggregation
#Whole data frame
#print(df.mean(numeric_only=True))
#print(df.sum(numeric_only=True))
#print(df.min(numeric_only=True))
#print(df.max(numeric_only=True))
#print(df.count)
group = df.groupby("Type 1")
df.columns = df.columns.str.strip()
print(group["Attack"].mean())
#print(df)