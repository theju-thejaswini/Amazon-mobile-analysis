import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("mobiles.csv")
plt.bar(df["product_name"], df["price"])
plt.title("Mobile Price Comparison")
plt.xlabel("Product Name")
plt.ylabel("Price")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()