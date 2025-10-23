"""
select specfic column
filter rows
combine multiple combination
column select-square brackets
rows filter-boolean condition

# Based on single codition
filtered_rows=df[df["column_name]> 50000]

# Based on multiple codition
filtered_row=df[(df["salary]>5000) & (df["colun2"]<80000)]
"""
import pandas as pd
data={
    "Name":['Ram','shyman','Raju','arjun','eshan','dilip','tina','sanju','manju','nandu','soni'],
    "Age":[56,55,23,54,31,66,61,26,13,44,25],
    "salary":[55000,46000,314000,580000,960000,456300,756000,463100,452300,321000,658900],
    "performance Score":[54,62,33,99,89,97,49,59,69,70,80]
}
df=pd.DataFrame(data)
print(df)
print("Single column")
print(df["Name"])
print("Multiple column")
subset=df[["Name","salary"]]
print(subset)