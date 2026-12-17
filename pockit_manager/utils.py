from models.products import Product
from models.stores import Store
from models.vouchers import Voucher
from models.coupon import Coupon
from models.user import User
from datetime import datetime
from data.db_logic import update_data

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
def add_product(store_name, name, brand, category, size, barcode, image_url, price):
    store_found = False
 
    for store in Store.all_stores:
        if store.name.strip().lower() == store_name.strip().lower():
            product = Product(name, brand, category, size, barcode, image_url, price)
            product.add_store(store)
            product.save_product()
            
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
            voucher.set_store(store)
            voucher.save_voucher()
            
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
            coupon.set_store(store)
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

            if len(store.products) == 0:
                print("Sorry, no products to display at the moment")   
               
                        
            for product in store.products:
             
                
                if product.name.lower().strip() == name.lower().strip():

                    product.last_checked = datetime.now().strftime("%d-%m-%Y, %H:%M:%S")
                    product.has_discount = True
                    product.new_price = new_price
                    product.discount_amount = discount_amount
                    product_found = True

                    updates = {
                        "has_discount": True,
                        "new_price": new_price,
                        "discount_amount": discount_amount,
                        "last_checked": product.last_checked
                    }

                    update_data("products", "barcode", product.barcode, updates)
                    
                    print("Product updated successfully")
                    break
                         
            
    if not store_found:
        raise ValueError("Could not find store")
    if not product_found:
        raise ValueError("Could not find product")


#display stores
def display_stores():
    if len(Store.all_stores) == 0:
        print("Sorry, no stores to display at the moment")

    for store in Store.all_stores:
        print(f"{store.name}")

#display all products
def display_products():
    if len(Product.all_products) == 0:
        print("Sorry, no products to display at the moment")    
    for product in Product.all_products:
        print(f"{product.name}, {product.brand}, {product.size} - {product.price}")

#display products in store
def display_store_products(store_name):
    store_found = False
    for store in Store.all_stores:
        if store.name.lower().strip() == store_name.lower().strip():
            store_found = True
            if len(store.products) == 0:
                print("Sorry, no products to display at the moment")
            for product in store.products:
                print(f"{product.name}, {product.brand}, {product.size} - {product.price}\n")
                
    if not store_found:
        raise ValueError ("Store not found")

def display_store_vouchers(store_name):
    store_found = False
    for store in Store.all_stores:
        if store.name.lower().strip() == store_name.lower().strip():
            store_found = True
            if len(store.vouchers) == 0:
                print("Sorry, no vouchers to display at the moment")            
            for voucher in store.vouchers:
                print(f"{voucher.code}\n")
                
    if not store_found:
        raise ValueError("Store not found")
        
def display_store_coupons(store_name):
    store_found = False
    for store in Store.all_stores:
        if store.name.lower().strip() == store_name.lower().strip():
            store_found = True
            if len(store.coupons) == 0:
                print("Sorry, no coupon to display at the moment")            
            for coupon in store.coupons:
                print(f"{coupon.code}\n")

            
    if not store_found:
        raise ValueError("Store not found")

def display_product(product_name):

    for product in Product.all_products:
        if product.name.lower().strip() == product_name.lower().strip():
            print(f"{product.name}, {product.size} - {product.price}\n")
        else:
            raise ValueError ("Product not found")





    

        
    

    





    