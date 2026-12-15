import pandas as pd
df = pd.read_csv("mobiles.csv")

brand_analysis = df.groupby("brand")["price"].mean()
print("BRAND-WISE AVERAGE PRICE")
print(brand_analysis)
print("\nHighest Average Price Brand:", brand_analysis.idxmax())
print("Average Price:", brand_analysis.max())