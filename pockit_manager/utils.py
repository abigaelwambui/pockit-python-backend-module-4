from models.products import Product
from models.stores import Store
from models.vouchers import Voucher
from models.coupon import Coupon
from models.user import User
from pathlib import Path
import json



#Adding a admin:
def add_admin(email, password):
    admin  = User(email, password)
    admin.save_user()

    print(f"Welcome to Pockit")


#Adding a store:
stores = []
def add_store(name, type, image_url, website):
    
    store = Store(name, type, image_url, website)
    store.save_store()

    print(f"{store.name} added successfully!")



#Adding products
products = []
def add_product(store_name, name, brand, category, size, barcode, image_url, price, last_checked):
    store_found = False
 
    for store in Store.all_stores:
        if store.name.strip().lower() == store_name.strip().lower():
            product = Product(name, brand, category, size, barcode, image_url, price, last_checked)
            product.save_product()
            store.add_product(product)
            print(f"{product.name} added successfully")

            store_found = True
            break
    if not store_found:
            raise ValueError("Couldn't find store")
    
        


#Add a Voucher
def add_voucher(store_name, code, discount_value, expiry_date, description, redemption_method):
    store_found = False

    for store in Store.all_stores:
        if store.name.strip().lower() == store_name.strip().lower():
            voucher = Voucher(code, discount_value, expiry_date, description, redemption_method)
            voucher.save_voucher()
            store.add_voucher(voucher)
            print("Voucher added successfully!")

            store_found = True
            break
    if not store_found:
        raise ValueError("Couldn't find the store")

    




#Add a Coupon
def add_coupon(store_name, code, discount_value, expiry_date, minimum_spend):

    store_found = False
    for store in Store.all_stores:
        if store.name.strip().lower() == store_name.strip().lower():
            coupon = Coupon(code, discount_value, expiry_date, minimum_spend)
            coupon.save_coupon()

            store.add_coupon(coupon)
            print("Coupon added successfully!")

            store_found = True

    if not store_found:
        raise ValueError ("Couldn't find the store")


        



#Update product
def update_product(store_name, name, new_price, discount_amount):
    store_found = False
    product_found = False
    
    for store in Store.all_stores:
        if store.name.strip().lower() == store_name.strip().lower():
            store_found = True
            
            for product in store.products:
                
                if product.name == name:

                    product.has_discount = True
                    product.new_price = new_price
                    product.discount_amount = discount_amount

                    product_found = True
                    print("Product updated successfully")
                    break
                         
    if not product_found:
        raise ValueError("Product cannot be found")             
    if not store_found:
        raise ValueError("Could not find store")


#display stores
def display_stores():
    db_path = Path("data/db.json")

    with open (db_path, "r") as file:
        data = json.load(file)
    
    for store in data["stores"]:
        print(f"{store["name"]}\n")

#display all products
def display_products():
    for product in Product.all_products:
        print(f"{product.name}, {product.size} - {product.prize}")

#display products in store
def display_store_products(store_name):
    store_found = False
    for store in Store.all_stores:
        if store.name.lower().strip() == store_name.lower().strip():
            for product in store.products:
                print(f"{product.name}, {product.size} - {product.price}\n")
                store_found = True
    if not store_found:
        raise ValueError ("Store not found")

def display_store_vouchers(store_name):
    store_found = False
    for store in Store.all_stores:
        if store.name.lower().strip() == store_name.lower().strip():
            for voucher in store.vouchers:
                print(f"{voucher.code}\n")
                store_found = True
    if not store_found:
        raise ValueError("Store not found")
        
def display_store_coupons(store_name):
    store_found = False
    for store in Store.all_stores:
        if store.name.lower().strip() == store_name.lower().strip():
            for coupon in store.coupons:
                print(f"{coupon.code}\n")

            store_found = True
    if not store_found:
        raise ValueError("Store not found")

def display_product(product_name):
    for product in Product.all_products:
        if product.name.lower().strip() == product_name.lower().strip():
            print(f"{product.name}, {product.size} - {product.price}\n")
        else:
            raise ValueError ("Product not found")





    

        
    

    





    