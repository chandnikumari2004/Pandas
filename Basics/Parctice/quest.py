import pandas as pd

# Sample retail sales data
data = {
   
    'Region': ['North', 'South', 'East', 'West', 'North', 'South', 'East', 'West', 'North', 'South'],
    'Product': ['A', 'B', 'C', 'A', 'B', 'C', 'A', 'B', 'C', 'A'],
    'Sales': [2500, 4000, 3000, 2000, 5000, 3500, 2700, 4200, 3900, 3100],
    'Discount': [5, 10, 0, 5, 15, 10, 0, 5, 10, 5],
    'Profit': [500, 800, 600, 400, 1000, 700, 550, 850, 750, 650]
}

df = pd.DataFrame(data)
# filter_row=df[(df['Sales']>200) & (df['Region']=="West")]

# group_rg=df.groupby('Region')['Sales'].sum()
# srt_sale=df.sort_values('Sales',ascending=True)
ren_col=df.rename(columns={'Discount':'dc'})
print(ren_col)

