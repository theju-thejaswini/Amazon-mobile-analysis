import pandas as pd
df = pd.read_csv("mobiles.csv")

def price_category(price):
    if price < 13000:
        return "Budget"
    elif price <= 15000:
        return "Mid-Range"
    else:
        return "Premium"

df["price_category"] = df["price"].apply(price_category)
print("MOBILE PRICE CATEGORIES")
print(df[["product_name", "price", "price_category"]])