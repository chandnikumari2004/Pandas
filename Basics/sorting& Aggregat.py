# sorting data: for 1 column sort_value(by="Col_name",true,inpalace=True):true=asc/false=desc,inplace -is used to modify orginal dataset

import pandas as pd
data={
    "Name":['Arun','Varun','Karan','kajal'],
    "Age":[45,23,31,30],
    "Salary":[100,500,420,143]
}
# df=pd.DataFrame(data)
# df.sort_values(by='Age',ascending=True,inplace=True)
# df.sort_values(by=["Age","Salary"],ascending=[True,False],inplace=True)
# Sorting age by desc
# print(df)

# grouping data 

data1={
    "Name":['Marun','Varun','Karan','Karan','Marun'],
    "Age":[45,23,31,31,45],
    "Salary":[100,500,420,600,803]
}
df=pd.DataFrame(data1)
# grouped=df.groupby('Age')["Salary"].sum()
# print(grouped)

#grouping multiple data:
grouped=df.groupby(['Age','Name'])["Salary"].sum()
print(grouped)
 


