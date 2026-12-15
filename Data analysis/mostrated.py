import pandas as pd
df = pd.read_csv("mobiles.csv")

most_reviewed = df.loc[df["reviews"].idxmax()]
print("MOST REVIEWED MOBILE")
print("Product Name:", most_reviewed["product_name"])
print("Brand:", most_reviewed["brand"])
print("Reviews:", most_reviewed["reviews"])
print("Rating:", most_reviewed["rating"])