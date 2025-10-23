import pandas as pd

# Employee info
df1 = pd.DataFrame({
    'EmpID': [101, 102, 103, 104],
    'Name': ['Amit', 'Bhavna', 'Chirag', 'Deepa'],
    'Age': [28, 34, 29, 40]
})

# Salary info
df2 = pd.DataFrame({
    'EmpID': [105, 106, 107, 108],
    'Name': ['romit', 'himmat', 'hattia', 'eshu'],
    'Age': [28, 34, 29, 40]
})
# concatenate vertically
# df_concat=pd.concat([df1,df2],ignore_index=True)
df_concat=pd.concat([df1,df2],axis=1 ,ignore_index=True)
print(df_concat)