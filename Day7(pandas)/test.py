# import pandas as pd
# data = {"Day": [400,500],"Day2": 450, "day3": 430}
# df = pd.Series(data , index =["Day","Day2"])
# print(df)


# import pandas as pd
# data ={
#     "qmarks": [420,380,390],
#     "duration": [50,40,45]
# }
# df =pd.DataFrame(data)
# print(df)
# print(df.loc[0]) #Row in series
# print(df.loc[[0]]) #In table format 
# print(df.loc[[0,1,2]]) #In table format in order
# df.index=['d1','d2','d3']
# print(df)
# df.columns = ['s1','s2'1        ]
# print(df)

#-------SLICING-------

# import pandas as pd 
# df= pd.DataFrame([['a','b',1,2],['c','d',34,56],['e','f',3,44],['g','h',4,5]], columns=['Col1','Col2','Col3','Col4'])
# print(df)
# df.index=['r1','r2','r3','r4']
# res = df.loc['r1':'r4','Col1':'Col2']
# print(res)
# res = df.iloc[0:4,0:3]   
# print(res)

# import pandas as pd 
# df= pd.DataFrame([['a','b',1,2],['c','d',34,56],['e','f',3,44],['g','h',4,5]], columns=['Col1','Col2','Col3','Col4'])
# print(df)

# df.iloc[1, 2:] = [100, 200]
# print(df)

# res = df.drop(3)
# print(res)



import pandas as pd 
df= pd.DataFrame([['a','b',1,2],['c','d',34,56],['e','f',3,44],['g','h',4,0]], columns=['Col1','Col2','Col3','Col4'])
df.index=['r1','r2','r3','r4']
print(df)

# result = df[df['Col4'] !=0]
# print(df['Col4'] !=0)

result = df.drop(['r1','r4'])
print(result)
