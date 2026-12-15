import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("mobiles.csv")
plt.figure(figsize=(9, 5))
plt.bar(df["product_name"], df["reviews"])
plt.title("Mobile Reviews Comparison")
plt.xlabel("Mobile Name")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()