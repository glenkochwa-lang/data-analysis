
import pandas as pd
try:
    df = pd.read_json("C:/Users/glenk/Desktop/output.json")
    print(df)
except FileNotFoundError:
    print("File doesn't exist")
    
