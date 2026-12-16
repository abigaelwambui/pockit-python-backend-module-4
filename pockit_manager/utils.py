from products import Product
from stores import Store
from vouchers import Voucher
from coupon import Coupon
from user import User
from pathlib import Path
import json


#Adding a admin:
def add_admin(email, password):
    admin  = User(email, password)
    admin.save_user()

    print(f"Welcome to Pockit {admin}")


#Adding a store:
stores = []
def add_store(name, type, image_url, website):
    store = Store(name, type, image_url, website)
    store.save_store()

    print(f"{store.name} added successfully!")



#Adding products
products = []
def add_product(store_name, name, brand, category, size, barcode, image_url, price, last_checked):
     try:
        for store in Store.all_stores:
            if store.name.strip().lower() == store_name.strip().lower():
                product = Product(name, brand, category, size, barcode, image_url, price, last_checked)
                product.save_product()
                store.add_product(product)
                print(f"{product} added successfully")
            else:
                raise ValueError("Couldn't find store")
     except ValueError as e:
         print(e)
        


#Add a Voucher
def add_voucher(store_name, code, discount_value, expiry_date, description, redemption_method):
    try:

        for store in Store.all_stores:
            if store.name.strip().lower() == store_name.strip().lower():
                voucher = Voucher(code, discount_value, expiry_date, description, redemption_method)
                voucher.save_voucher()
                store.add_voucher(voucher)
                print("Voucher added successfully!")
            else:
                raise ValueError("Couldn't find the store")

    except ValueError as e:
        print(e)
    




#Add a Coupon
def add_coupon(store_name, code, discount_value, expiry_date, minimum_spend):

    try:
        for store in Store.all_stores:
            if store.name.strip().lower() == store_name.strip().lower():
                coupon = Coupon(code, discount_value, expiry_date, minimum_spend)
                coupon.save_coupon()

                store.add_coupon(coupon)
                print("Coupon added successfully!")

            else:
                raise ValueError ("Couldn't find the store")
    
    except ValueError as e:
        print(e)

        



#Update product
def update_product(store_name, name, new_price, discount_amount):
    try:
        for store in Store.all_stores:
            if store.name.strip().lower() == store_name.strip().lower():
                for product in store.products:
                    if product.name == name:
                        product.has_discount = True
                        product.new_price = new_price
                        product.discount_amount = discount_amount

                        print("Product updated successfully")

                    else:
                        raise ValueError("Product cannot be found")                
            else:
                raise ValueError("Could not find store")
    except ValueError as e:
        print(e)

#display stores
def display_stores():
    for store in Store.all_stores:
        print(f"1. {store.name}\n")

#display products in store
def display_store_products(store_name):
    for store in Store.all_stores:
        if store.name.lower().strip() == store_name.lower().strip():
            for product in store.products:
                print(f"1. {product.name}\n")
        else:
            raise ValueError ("Store not found")

def display_store_vouchers(store_name):
    for store in Store.all_stores:
        if store.name.lower().strip() == store_name.lower().strip():
            for voucher in store.vouchers:
                print(f"1. {voucher.code}")
    

        
    

    





    