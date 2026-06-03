import pandas as pd
s = pd.Series([10,20,30,40,50],index=['a','b','c','d','e'])
#s = pd.Series([10,20,30,40,50])
s.loc['c'] = 100
#print(s[s >= 40])
calories = {'Day1': 2310,
            'Day2' : 1910,
            'Day3' : 1000,
            'Day4' : 1500,
            'Day5' : 1800,
            'Day6' : 2000,
            'Day7' : 1900}
calories['Day3'] += 300
series = pd.Series(calories)
print(series[series >= 1500])

