import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("mobiles.csv")
brand_counts = df["brand"].value_counts()
plt.bar(brand_counts.index, brand_counts.values)
plt.title("Brand Count")
plt.xlabel("Brand")
plt.ylabel("Count")
plt.show()