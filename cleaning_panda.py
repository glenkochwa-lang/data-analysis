import pandas as pd
df = pd.read_csv("C:/Users/glenk/Desktop/pikamon.csv")
#remove entire columns
#print(df.drop(columns=["Legendary"]))
#Handlig missing data
#df = df.dropna(subset=["Type 2"]) #Removes rows with no values in type2
df = df.fillna({"Type 2" : "Naruto"}) #fills with naruto
#fix inconsistent values
df["Type 1"] = df["Type 1"].replace({"Grass" : "GRASS",
                                     "Water" : "WATER",
                                     "Fire" : "FIRE"})
df["Type 2"] = df["Type 2"].replace({"Poison" : "POISON",
                                     "Naruto" : "NARUTO"})
#standardize text
df["Name"] = df["Name"].str.upper()

print(df)
