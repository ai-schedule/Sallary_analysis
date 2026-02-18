import pandas as pd
import numpy as np


df = pd.read_csv("data.csv")
print("original data:\n",df)

df = df.drop_duplicates()

df["salary"]=df["salary"].fillna(df["salary"].mean())

df["bonus"]= df["bonus"].fillna(0)

df["total_compensation"]=df["salary"]+df["bonus"]

department_salary=df.groupby("department")["total_compensation"].mean()

highest_paid=df.loc[df["total_compensation"].idxmax()]

summary=df.describe()

print("\n\n\n\tCleaned Data:-\n",df)

print("\n\n\n\tAverage Compensation by Department:-\n",department_salary)

print ("\n\n\n\tHighest Paid Employee:-\n",highest_paid)

print("\n\n\n\tSummary Statistics:\n",summary)

