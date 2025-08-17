import pandas as pd
data = {
    'Region':['North','South','North','West','South'],
    'Sales':[100,200,708,200,550]
}
df = pd.DataFrame(data)
regional_sales = df.groupby('Region')['Sales'].sum()
print(regional_sales)
summary = df.groupby('Region').agg({'Sales':['sum','mean','count']})
print(summary)
'''
O/P

Region
North    808
South    750
West     200
Name: Sales, dtype: int64

       Sales             
         sum   mean count
Region                   
North    808  404.0     2
South    750  375.0     2
West     200  200.0     1

'''