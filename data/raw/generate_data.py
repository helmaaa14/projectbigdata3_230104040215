import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphone",
            "Webcam", "USB Hub", "SSD", "RAM", "Printer",
            "Speaker", "Charger"]

categories = {
    "Laptop": "Electronics", "Mouse": "Accessories", "Keyboard": "Accessories",
    "Monitor": "Electronics", "Headphone": "Audio", "Webcam": "Electronics",
    "USB Hub": "Accessories", "SSD": "Storage", "RAM": "Storage",
    "Printer": "Electronics", "Speaker": "Audio", "Charger": "Accessories"
}

rows = []
for i in range(1, 1001):
    product = random.choice(products)
    quantity = random.randint(1, 10)
    price = round(random.uniform(50000, 5000000), 0)
    total = quantity * price
    date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 364))
    rows.append({
        "order_id": f"ORD{i:04d}",
        "customer_id": f"CUST{random.randint(1,200):03d}",
        "product": product,
        "category": categories[product],
        "quantity": quantity,
        "price": price,
        "total_amount": total,
        "order_date": date.strftime("%Y-%m-%d"),
        "status": random.choice(["completed", "completed", "completed", "cancelled"])
    })

df = pd.DataFrame(rows)
df.to_csv("data/raw/ecommerce_orders.csv", index=False)
print(f"Dataset created: {len(df)} rows")
print(df.head())

