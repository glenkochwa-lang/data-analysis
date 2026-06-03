import pandas as pd
import json

data = {
    "Name": ["John", "Mary","Patrick"],
    "Age": [20, 25, 33]
}
df = pd.DataFrame(data,index=["a","b","c"])
df['Job'] = ['Cook','Waiter','Cashier']
new = pd.DataFrame({'Name': 'Sandy','Age': 23,'Job': 'Scientsit'},index=['d'])
df = pd.concat([df,new])
print(df)


