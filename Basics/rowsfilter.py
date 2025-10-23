import pandas as pd
data={
    "Name":['Ram','shyman','Raju','arjun','eshan','dilip','tina','sanju','manju','nandu','soni'],
    "Age":[56,55,23,54,31,66,61,26,13,44,25],
    "salary":[55000,46000,31400,580000,960000,456300,756000,463100,452300,321000,658900],
    "performance_Score":[54,62,33,99,89,97,49,59,69,70,80]
}
df=pd.DataFrame(data)
print(df)
print("Applying row filter")
print("Employee with salary >50000")
high_salary=df[df["salary"]>50000]
print(high_salary)
print("Applying row filter with 2 condition")

age_based=df[(df["salary"]>50000) & (df["Age"]>40)]
print("Employee list age >40 + salary >50000")
print(age_based)

# OR condition using:
filter=df[(df['Age']>50) | (df['performance_Score']>90)]
print("age >50 + performance score>90")
print(filter)
