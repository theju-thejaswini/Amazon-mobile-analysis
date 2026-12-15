import pandas as pd
df = pd.read_csv("mobiles.csv")
print("MOBILE PRICE ANALYSIS")
print("Average Price:", df["price"].mean())
print("Highest Price:", df["price"].max())
print("Lowest Price:", df["price"].min())
print("Average Rating:", df["rating"].mean())