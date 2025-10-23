import pandas as pd
data={
    "Name":['Ram','shyman','Raju','arjun','eshan','dilip','tina','sanju','manju','nandu','soni'],
    "Age":[56,55,23,54,31,66,61,26,13,44,25],
    "salary":[55000,46000,314000,580000,960000,456300,756000,463100,452300,321000,658900],
    "performance_Score":[54,62,33,99,89,97,49,59,69,70,80]
}
df=pd.DataFrame(data)
# print(df)
# loc[row_index,"col_name"]=new_val
# df.loc[0,'salary']=66000
# print(df)
# print("Increassing salary by 5% in same column")
# df['salary']=df['salary']*1.05
# print(df)

print("Removing single columns")
# df.drop(Column=["ColumnName"],inplace=True)

# df.drop(columns=['performance_Score'], inplace=True)
# print(df)
print("Removing Multiple columns")
# df.drop(columns=['performance_Score','Age','salary'], inplace=True)
print(df)
