import pandas as pd
df = pd.read_csv("mobiles.csv")
brand_count = df["brand"].value_counts()
print("NUMBER OF MOBILES BY BRAND")
print(brand_count)
print("\nMost Popular Brand:", brand_count.idxmax())
print("Number of Products:", brand_count.max())