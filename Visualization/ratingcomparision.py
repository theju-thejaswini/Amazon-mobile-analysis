import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("mobiles.csv")
plt.bar(df["product_name"], df["rating"])
plt.title("Mobile Rating Comparison")
plt.xlabel("Product Name")
plt.ylabel("Rating")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()