import os
import random
import pandas as pd
from faker import Faker

fake = Faker("en_IN")
random.seed(42)
Faker.seed(42)

# Create data folder
os.makedirs("data", exist_ok=True)

# Indian names and cities
cities = [
    "Hyderabad", "Bengaluru", "Chennai",
    "Mumbai", "Pune", "Vijayawada",
    "Visakhapatnam", "Delhi"
]

membership_tiers = ["Silver", "Gold", "Platinum"]
customer_status = ["Active", "Inactive"]

# Generate customers
customers = []

for i in range(1, 201):
    customers.append({
        "customer_id": i,
        "customer_name": fake.name(),
        "email": fake.email(),
        "phone": fake.phone_number(),
        "city": random.choice(cities),
        "registration_date": fake.date_between(
            start_date="-2y", end_date="today"
        ).isoformat(),
        "status": random.choice(customer_status)
    })

customers_df = pd.DataFrame(customers)

# Generate loyalty accounts
loyalty_accounts = []

for i in range(1, 201):
    total_points = random.randint(100, 2000)
    available_points = random.randint(0, total_points)

    loyalty_accounts.append({
        "account_id": i,
        "customer_id": i,
        "total_points": total_points,
        "available_points": available_points,
        "membership_tier": random.choice(membership_tiers)
    })

loyalty_df = pd.DataFrame(loyalty_accounts)

# Generate transactions
transactions = []

for i in range(1, 501):
    customer_id = random.randint(1, 200)
    amount = round(random.uniform(150, 2500), 2)

    transactions.append({
        "transaction_id": i,
        "customer_id": customer_id,
        "transaction_date": fake.date_between(
            start_date="-1y", end_date="today"
        ).isoformat(),
        "amount_inr": amount,
        "points_earned": int(amount // 10),
        "payment_status": "Completed"
    })

transactions_df = pd.DataFrame(transactions)

# Generate rewards
rewards = [
    {
        "reward_id": 1,
        "reward_name": "10% Discount",
        "points_required": 100,
        "reward_type": "Discount"
    },
    {
        "reward_id": 2,
        "reward_name": "Free Dessert",
        "points_required": 150,
        "reward_type": "Free Item"
    },
    {
        "reward_id": 3,
        "reward_name": "20% Discount",
        "points_required": 250,
        "reward_type": "Discount"
    }
]

rewards_df = pd.DataFrame(rewards)

# Save CSV files
customers_df.to_csv("data/customers.csv", index=False)
loyalty_df.to_csv("data/loyalty_accounts.csv", index=False)
transactions_df.to_csv("data/transactions.csv", index=False)
rewards_df.to_csv("data/rewards.csv", index=False)

print("Synthetic data generated successfully!")
print("Customers:", len(customers_df))
print("Loyalty accounts:", len(loyalty_df))
print("Transactions:", len(transactions_df))
print("Rewards:", len(rewards_df))