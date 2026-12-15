import pandas as pd
df = pd.read_csv("mobiles.csv")
average_price = df["price"].mean()
highest_price = df["price"].max()
lowest_price = df["price"].min()
average_rating = df["rating"].mean()
highest_rated = df.loc[df["rating"].idxmax()]
most_reviewed = df.loc[df["reviews"].idxmax()]
brand_count = df["brand"].value_counts()

def price_category(price):
    if price < 13000:
        return "Budget"
    elif price <= 15000:
        return "Mid-Range"
    else:
        return "Premium"

df["price_category"] = df["price"].apply(price_category)
category_count = df["price_category"].value_counts()

report = f"""
MOBILE PRICE ANALYSIS REPORT
Total Mobiles: {len(df)}
Average Price: Rs. {average_price:.2f}
Highest Price: Rs. {highest_price}
Lowest Price: Rs. {lowest_price}
Average Rating: {average_rating:.2f}
Highest Rated Mobile: {highest_rated['product_name']}
Rating: {highest_rated['rating']}
Most Reviewed Mobile: {most_reviewed['product_name']}
Reviews: {most_reviewed['reviews']}
BRAND-WISE PRODUCT COUNT
{brand_count.to_string()}
PRICE CATEGORY COUNT
{category_count.to_string()}
"""
with open("mobile_analysis_report.txt", "w") as file:
    file.write(report)
print("Project report generated successfully!")
print(report)