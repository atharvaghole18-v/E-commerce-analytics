import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker()
np.random.seed(42)

CATEGORIES = ["Electronics", "Clothing", "Books", "Home & Kitchen", "Sports"]
REGIONS = ["North", "South", "East", "West"]

def generate_sales_data(n=5000):
    data = []
    for _ in range(n):
        order_date = fake.date_between(start_date="-2y", end_date="today")
        category = random.choice(CATEGORIES)
        quantity = random.randint(1, 10)
        unit_price = round(random.uniform(10, 500), 2)
        discount = round(random.uniform(0, 0.3), 2)
        revenue = round(quantity * unit_price * (1 - discount), 2)

        data.append({
            "order_id": fake.uuid4(),
            "customer_id": f"CUST{random.randint(1000, 3000)}",
            "order_date": order_date,
            "category": category,
            "product_name": fake.word().capitalize() + " " + category[:-1],
            "quantity": quantity,
            "unit_price": unit_price,
            "discount": discount,
            "revenue": revenue,
            "region": random.choice(REGIONS),
            "payment_method": random.choice(["Credit Card", "UPI", "Net Banking", "COD"]),
            "returned": random.choices([0, 1], weights=[0.9, 0.1])[0]
        })

    df = pd.DataFrame(data)
    # Introduce some nulls for cleaning practice
    df.loc[df.sample(frac=0.02).index, "region"] = None
    df.loc[df.sample(frac=0.01).index, "payment_method"] = None
    df.to_csv("data/sales_data.csv", index=False)
    print(f"✅ Generated {n} rows → data/sales_data.csv")

if __name__ == "__main__":
    generate_sales_data()