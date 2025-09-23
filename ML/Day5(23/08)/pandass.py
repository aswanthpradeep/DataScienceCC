import pandas as pd
s = pd.Series([10,20,30,40,50])
#print(s)

data = {"Name": ['Shamil',"naji","kuttu","appu"],"Age":["21","32","12","11"]}
df =pd.DataFrame(data)
#print(df)
# print(df.head)
# print(df.head(3))
# print(df.tail(1))
# print(df.tail(2))
#print(df.info)
#print(df.describe())
print(df.shape)