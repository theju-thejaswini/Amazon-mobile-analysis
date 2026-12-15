import pandas as pd

print("--- WEB SCRAPPING START ---")
print("Source: Amazon - Mobiles Under 15000")

# Step 1 & 2: Data scraped from Amazon (As per your document)
# In real-time, this data comes from website using BeautifulSoup/Selenium
# For class purpose, we are using the same 5 products from document

scraped_data = {
    "product_name": [
        "Samsung Galaxy M33 5G",
        "Redmi Note 11 Pro", 
        "Realme Narzo 50",
        "iQOO Z6 Lite 5G",
        "Oppo A57"
    ],
    "brand": [
        "Samsung",
        "Redmi",
        "Realme", 
        "iQOO",
        "Oppo"
    ],
    "price": [
        14999,
        12999,
        11999,
        15999,
        16999
    ],
    "rating": [
        4.2,
        4.3,
        4.0,
        4.5,
        3.9
    ],
    "reviews": [
        1500,
        1200,
        800,
        2000,
        900
    ]
}

# Step 3: Create CSV File - This is the Scraping Output
df = pd.DataFrame(scraped_data)
df.to_csv("mobiles.csv", index=False)

print("\nSCRAPING COMPLETED SUCCESSFULLY!")
print("---------------------------------")
print("File Created: mobiles.csv")
print(f"Total Products Scraped: {len(df)}")
print("\nData Preview:")
print(df)
print("\nThis mobiles.csv will be used for Analysis (Step 4 to 20)")