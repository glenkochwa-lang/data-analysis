import pandas as pd
df = pd.read_csv('C:/Users/glenk/Desktop/Projects/messy.csv')
#print(df.head(10)) 
#print(df.info())
#print(df.isnull().to_string())
#print(df.shape)
#print(df.columns)
#print(df.describe)
#print(df.isnull().sum())
#print(df.dropna().to_string()) #drops rows that are null
#print(df.dropna(axis=1))  #drops columns
#print(df.fillna(0).to_string()) # fills null values with zeros
#print(df.to_string())
#print(df.ffill().to_string()) #forward fill carries last observation forward 
#print(df.bfill().to_string())  #back fill uses the next valid observation to fill the gap
#print(f"{df.mean(numeric_only=True)}")
#print(df.to_string())
#print(df.duplicated()) # returns true or false
#print(df.drop_duplicates())
#print(df.dtypes)
df.rename(columns={"zeta": "Tekzz"},inplace=True) #replacing columns name

#df.columns = df.columns.str.lower() 
#df.columns = df.columns.str.strip()
df.columns = [c.lower().strip() for c in df.columns]
#df.drop('tekzz', axis=1, inplace=True)  #drops columns
#df.drop(index=0, inplace=True) #drops rows
#df.reset_index(drop=True, inplace=True)
#df.set_index("tekzz",inplace=True)
# Category (A-Z), then Price (High to Low)
#df_sorted = df.sort_values(
    #by=['tekzz', 'alpha'], 
    #ascending=[True, False])

#df = df.sort_values(by="alpha", ascending=True) #sorting by values in ascending
#df =df.sort_index()
group = df.groupby('alpha')              
print(group['beta'].mean())
