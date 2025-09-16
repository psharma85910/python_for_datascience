
import pandas as pd
data={
    'student':["prince",'shobhit',"abhay","sachin"],
    'rollno':[1,2,3,4],
    "class":["A","B","C","D"]
}
print(data)
df=pd.DataFrame(data)
print(df)

print(df.dtypes)

print(df.shape)

df
