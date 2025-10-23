import pandas as pd
data={
    "Name":['Ram','shyman','Raju','arjun','eshan','dilip','tina','sanju','manju','nandu','soni'],
    "Age":[56,55,23,54,31,66,61,26,13,44,25],
    "salary":[55000,46000,314000,580000,960000,456300,756000,463100,452300,321000,658900],
    "performance Score":[54,62,33,99,89,97,49,59,69,70,80]
}
df=pd.DataFrame(data)
print(df)

df['Bonus']=df['salary']*0.1
# print(df)
# insert[postion,col_name,col_val]
df.insert(0,"Emp_id",[1,2,3,4,5,6,7,8,9,10,11])
print(df)