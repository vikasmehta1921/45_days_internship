import pandas as pd
data = {
    "Subject" : ["python","java","C++"],
    "marks":[90,98,87],
    "grade":["A++","O","A++"]
}
df = pd.DataFrame(data)
print(df)
print(type(df))
print(pd.__version__)

