import pandas as pd

# Employee info
df1 = pd.DataFrame({
    'EmpID': [101, 102, 103, 104],
    'Name': ['Amit', 'Bhavna', 'Chirag', 'Deepa'],
    'Age': [28, 34, 29, 40]
})

# Salary info
df2 = pd.DataFrame({
    'EmpID': [101, 102, 103, 106],
    'Salary': [50000, 60000, 55000, 70000]
})

# df_merge=pd.merge(df1,df2 , on="EmpID",how="inner")
# print("Inner Join")
# df_merge=pd.merge(df1,df2 , how="cross")
# print("Cross Join")
# print(df_merge)
