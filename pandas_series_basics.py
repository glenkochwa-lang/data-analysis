import pandas as pd 
student = {'Day1' : 1200,
           'Day2' : 1500,
           'Day3' : 1800,
           'Day4' : 2000,
           'Day5' : 2200,
           'Day6' : 2500}
series = pd.Series(student)
print(series) 
print(series.loc['Day1']) # location by label
print(series.iloc[0])  # Location by index
print(series[series >=1600]) #filtering 
print(series.head()) # prints first 5 values
print(series.tail())      # last 5 values
print(series.values)      # returns numpy array
print(series.index) 
print(series.shape) #dimensions
