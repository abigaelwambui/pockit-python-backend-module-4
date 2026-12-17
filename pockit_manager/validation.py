import re
import json
from pathlib import Path
from datetime import datetime

categories = ["Food & Groceries", "Beverages", "Dairy & Eggs", "Bakery", "Fruits & Vegetables", "Meat & Seafood", "Snacks & Confectionery", "Cooking & Baking", "Personal Care", "Beauty & Cosmetics", "Health & Wellness", "Baby Products", "Cleaning & Household", "Home & Kitchen", "Electronics & Accessories", "Clothing & Fashion", "Footwear", "Stationery & Office Supplies", "Pet Supplies", "Sports & Outdoors", "Toys & Games", "Automotive", "Other"]
types = ["Supermarket", "Hypermarket", "Convenience Store", "Wholesale Store", "Online Retailer", "Pharmacy", "Electronics Store", "Clothing & Fashion Store", "Beauty & Cosmetics Store", "Home & Furniture Store", "Hardware Store", "Department Store", "Bookstore & Stationery", "Sports & Outdoor Store", "Baby & Kids Store", "Pet Store", "Specialty Food Store", "General Retail Store", "Other"]
url_pattern = r'^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/\S*)?$'

#Validate user input
def validate_input(input):
    if len(input.strip()) <= 0 :
        raise ValueError ("Input cannot be empty!")
    

#Validate email
def validate_email(email):
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if not re.match(email_pattern, email):
        raise ValueError("Invalid email format.")
    
    db_path = Path("data/user.json")


    with open (db_path, "r") as file:
        data = json.load(file)

    for user in data["users"]:
        if user["email"] == email:
            raise ValueError("The email already has an account")
    
        


#Validate password
def validate_password(password):
    password_pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$'

    if not re.match(password_pattern, password):
        raise ValueError("Invalid password format.")
    

    db_path = Path("data/user.json")

    with open (db_path, "r") as file:
        data = json.load(file)

    for user in data["users"]:
        if user["password"] == password:
            raise ValueError("Use stronger password.")
         


#Authenticate user
def authenticate_user(email, password):
    db_path = Path("data/user.json")

    with open (db_path, "r") as file:
        data = json.load(file)

    for user in data["users"]:
        if user["email"] == email and user["password"] == password:
            return True
    
    raise ValueError("Wrong email or password")


#Check if store is already in the server
def store_exists(name):
    db_path = Path("data/db.json")

    with open (db_path, "r") as file:
        data = json.load(file)

    for store in data["stores"]:
        if store["name"].strip().lower() == name.strip().lower():
            return True
    return False

#Store does not exist
def store_does_not_exist(name):
    db_path = Path("data/db.json")

    with open (db_path, "r") as file:
        data = json.load(file)

    for store in data["stores"]:
        if store["name"].strip().lower() == name.strip().lower():
            raise ValueError("A store with this name already exists!")
             

#Check if store type exists
def validate_store_type(type):
    if type not in types:
        raise ValueError("Store type invalid!")
    

#Check if product category is valid
def validate_category(category):
    if category not in categories:
        raise ValueError("Invalid category!")

#validate the barcode
def validate_barcode(barcode):
    if not re.fullmatch(r'(\d{8}|\d{13})', barcode):
        raise ValueError("Invalid barcode. Please enter a new code.")

    db_path = Path("data/db.json")

    with open (db_path, "r") as file:
        data = json.load(file)

    for product in data["products"]:
        if product["barcode"] == barcode:
            raise ValueError("Invalid barcode. Please enter a new code.")

#validate url
def validate_url(url):
    if not re.match(url_pattern, url):
        raise ValueError("Invalid url!")


#Validate price
def validate_price(price):
    try:
        if float(price) <= 0:
            raise ValueError("Price must be greater than zero.")
        
    except ValueError:
        raise ValueError ("Please enter a valid positive number.")


#validate last checked
def validate_last_checked(last_checked):
    if len(last_checked) <= 0:
        raise ValueError("Due date cannot be empty!")
    try:
        datetime.strptime(last_checked, "%d-%m-%Y")
    except ValueError:
        raise ValueError("Invalid date format. Please use DD-MM-YYYY")
    


