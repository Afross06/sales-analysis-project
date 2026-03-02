import pandas as pd
import random
from datetime import datetime, timedelta

num_rows = 300  
products = [
    ("Laptop", "Electronics", 750),
    ("Smartphone", "Electronics", 500),
    ("Headphones", "Electronics", 80),
    ("Office Chair", "Furniture", 120),
    ("Desk", "Furniture", 200),
    ("Water Bottle", "Accessories", 15),
    ("Backpack", "Accessories", 45),
    ("Running Shoes", "Clothing", 60),
    ("T-shirt", "Clothing", 25),
    ("Jacket", "Clothing", 90)
]
start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 12, 31)

rows = []
for _ in range(num_rows):
    product, category, price = random.choice(products)
    date = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))
    quantity = random.randint(1, 5)
    rows.append([date.strftime("%Y-%m-%d"), product, category, quantity, price])

df = pd.DataFrame(rows, columns=["Date", "Product", "Category", "Quantity", "UnitPrice"])

df.to_csv("sales_data.csv", index=False)

print("✅ sales_data.csv created successfully!")
