import re
import json
from pathlib import Path

categories = ["Food & Groceries", "Beverages", "Dairy & Eggs", "Bakery", "Fruits & Vegetables", "Meat & Seafood", "Snacks & Confectionery", "Cooking & Baking", "Personal Care", "Beauty & Cosmetics", "Health & Wellness", "Baby Products", "Cleaning & Household", "Home & Kitchen", "Electronics & Accessories", "Clothing & Fashion", "Footwear", "Stationery & Office Supplies", "Pet Supplies", "Sports & Outdoors", "Toys & Games", "Automotive", "Other"]
types = ["Supermarket", "Hypermarket", "Convenience Store", "Wholesale Store", "Online Retailer", "Pharmacy", "Electronics Store", "Clothing & Fashion Store", "Beauty & Cosmetics Store", "Home & Furniture Store", "Hardware Store", "Department Store", "Bookstore & Stationery", "Sports & Outdoor Store", "Baby & Kids Store", "Pet Store", "Specialty Food Store", "General Retail Store", "Other"]

#Validate user input
def validate_input(input):
    if len(input) <= 0 :
        raise ValueError ("Input cannot be empty!")

#Check if store is already in the server
def store_exists(name):
    db_path = Path("data/db.json")

    with open (db_path, "r") as file:
        data = json.load(file)

    for store in data["stores"]:
        if store["name"].strip().lower() == name.strip().lower():
            return True
    return False

#Check if store type exists
def validate_store_type(type):
    if type not in types:
        raise ValueError("Invalid category!")
    

#Check if 


