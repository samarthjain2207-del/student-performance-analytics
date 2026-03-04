import numpy as np
import mysql.connector
import pandas as pd
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Samarthjain",
    database="college"
)
df=pd.read_sql("select*from students",conn)
df["average"]=np.mean(df[["Maths","Science","english"]], axis=1)
average=np.mean(df["average"])
variation=np.std(df["average"])
topper=np.argmax(df["average"])
def student_grades(x):
    if x>=85:
        return "A"
    elif x>=70:
        return "B"
    elif x>=50:
        return "C"
    else:
        return "Fail"
df["Predected_grade"]=df["average"].apply(student_grades)
print(df)
print("whole class average score",average)
print("Deviation of class",variation)
print("Student scored highest marks in the class")
print(df.iloc[topper])