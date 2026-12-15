import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("mobiles.csv")

def price_category(price):
    if price < 13000:
        return "Budget"
    elif price <= 15000:
        return "Mid-Range"
    else:
        return "Premium"

df["price_category"] = df["price"].apply(price_category)
category_count = df["price_category"].value_counts()

plt.pie(category_count.values, labels=category_count.index, autopct="%1.1f%%")
plt.title("Price Category Distribution")
plt.show()