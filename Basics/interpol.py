# Interpollation: in place of missing val we place a estimated val
# advant: preserve data integrity,smooth trends,avoid data loss
# uses:time series data,numeric data,avoid droping rows, cannot work with name,id, categorial data,
# Types :linear,polynomial,time

import pandas as pd
data={
    "Name":['Ram','Shyam','Raju','arjun','eshan','dilip','tina','sanju','manju','nandu','soni'],
    "Age":[56,None,23,54,31,66,61,26,13,44,25],
    "salary":[55000,None,31400,580000,960000,456300,756000,463100,452300,321000,658900],
    "performance_Score":[54,None,33,99,89,97,49,59,69,70,80]
}
df=pd.DataFrame(data)
df.interpolate(method='linear',axis=0,inplace=True)

print(df)