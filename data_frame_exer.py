import pandas as pd
import json 
df = pd.read_csv('C:/Users/glenk/Desktop/new.csv')
#print(df.iloc[0]) # selection by row by index
#print(df['name']) # selection by columns name
#drop irrelevant data
#df = df.drop(columns=['Period', 'Type'])

print(df) # selection by label 
