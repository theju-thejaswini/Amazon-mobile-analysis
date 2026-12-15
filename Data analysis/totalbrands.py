import pandas as pd
df = pd.read_csv("mobiles.csv")
highest_rated = df.loc[df["rating"].idxmax()]
print("HIGHEST RATED MOBILE")
print("Product Name:", highest_rated["product_name"])
print("Brand:", highest_rated["brand"])
print("Rating:", highest_rated["rating"])
print("Reviews:", highest_rated["reviews"])