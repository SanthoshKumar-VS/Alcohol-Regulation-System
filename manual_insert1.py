# manual_insert.py
from pymongo import MongoClient
from datetime import datetime

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client['alcohol_regulation']
shop_owners_collection = db['shop_owners']

# Delete any existing sample shop owners (optional, for clean insert)
shop_owners_collection.delete_many({"type": "shop_owner"})

# Sample shop owners
sample_shop_owners = [
    {
        "type": "shop_owner",
        "email": "praveenvsk031@gmail.com",
        "license_number": "TN01CN001",
        "password": "password123",
        "created_at": datetime.now()
    },
    {
        "type": "shop_owner",
        "email": "owner2@example.com",
        "license_number": "TN01CN002",
        "password": "password123",
        "created_at": datetime.now()
    },
    {
        "type": "shop_owner",
        "email": "owner3@example.com",
        "license_number": "TN01CN003",
        "password": "password123",
        "created_at": datetime.now()
    },
    {
        "type": "shop_owner",
        "email": "owner4@example.com",
        "license_number": "TN01CN004",
        "password": "password123",
        "created_at": datetime.now()
    },
    {
        "type": "shop_owner",
        "email": "owner5@example.com",
        "license_number": "TN01CN005",
        "password": "password123",
        "created_at": datetime.now()
    }
    # 👉 You can add up to 25 shop owners like this
]

# Insert sample shop owners
result = shop_owners_collection.insert_many(sample_shop_owners)
print(f"Inserted {len(result.inserted_ids)} shop owners into MongoDB.")
