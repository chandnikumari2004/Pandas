import pandas as pd
data={
    "Name":['Ram',None,'Raju','arjun','eshan','dilip','tina','sanju','manju','nandu','soni'],
    "Age":[56,None,23,54,31,66,61,26,13,44,25],
    "salary":[55000,None,31400,580000,960000,456300,756000,463100,452300,321000,658900],
    "performance_Score":[54,None,33,99,89,97,49,59,69,70,80]
}
df=pd.DataFrame(data)
print(df)
# print(df.isnull().sum())

# Removing/drop missing value
# dropna()method
# axis=0 is for row/axis=1 for column

# df.dropna(axis=0,inplace=True) 
# print(df)

# Filling missing value
# fillna(default_val,inplace=True)
# for age here we fill mean of age :
# df['Age'].fillna(df['Age'].mean(),inplace=True) 
# df['salary'].fillna(df['salary'].mean(),inplace=True) 
# df['performance_Score'].fillna(df['performance_Score'].mean(),inplace=True) 


print(df)