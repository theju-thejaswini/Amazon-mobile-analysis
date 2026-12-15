import pandas as pd
df = pd.read_csv("mobiles.csv")
print("MISSING VALUES")
print(df.isnull().sum())
print("\nDATASET SHAPE")
print(df.shape)
df.info()