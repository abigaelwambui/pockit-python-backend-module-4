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
            store_found = True

            #Check whether the product is already in this store
            for product in store.products:
                if product.barcode == barcode:
                    raise ValueError ("Product already exists in this store.")

            #Check existing product
            product = None

            for existing_product in Product.all_products:
                if existing_product.barcode == barcode:
                    product = existing_product
                    break

                #Create new product only if it doesn't already exist
            is_new_product = product is None


            if is_new_product:
                product = Product(name, brand, category, size, barcode, image_url)

            product.add_store(store)

            #store-specific information
            store.prices[barcode] = {
                "price": price,
                "has_discount": False,
                "new_price": None,
                "discount_amount": 0,
                "last_checked": datetime.now().strftime("%d-%m-%Y, %H:%M:%S")
            }

                #Save new product or update the existing product's store list to db.json
            if is_new_product:
                product.save_product()

            else:
                update_data("products", "barcode", product.barcode, {"stores": [s.name for s in product.stores]})

            update_data("stores", "name", store.name, {"prices": store.prices})


            print(f"{product.name} added successfully to {store.name}")
            return
        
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
def update_product(store_name, name, brand, new_price, discount_amount):
    store_found = False
    
    
    for store in Store.all_stores:
        if store.name.strip().lower() == store_name.strip().lower():
            store_found = True

            if not store.products:
                raise ValueError("Sorry, this store has no products.")   
               
                        
            for product in store.products:
                
                if product.name.lower().strip() == name.lower().strip() and product.brand.strip().lower() == brand.lower().strip():

                    #Get product's price information for this store
                    price_info = store.prices.get(product.barcode)

                    if price_info is None:
                        raise ValueError("No price information found for this product.")

                    #Update the store-specific price information
                    price_info["has_discount"] = True
                    price_info["new_price"] = new_price
                    price_info["discount_amount"] = discount_amount
                    price_info["last_checked"] = datetime.now().strftime("%d-%m-%Y, %H:%M:%S")


                    #Save the updated store record in db.json

                    update_data("stores", "name", store.name, {"prices": store.prices})
                    
                    print("Product updated successfully")
                    return
            raise ValueError("Could not find product in this store.")
       

    if not store_found:
        raise ValueError("Could not find store")            




#display stores
def display_stores():
    if len(Store.all_stores) == 0:
        print("Sorry, no stores to display at the moment")

    print("\nFeatured Stores:")
    for store in Store.all_stores:
        
        print(f" - {store.name}")

#display all products
def display_products():
    if not Product.all_products:
        print("Sorry, no products to display at the moment")    
        return

    print("\nAll Products:")
    for product in Product.all_products:
        
        print(f"\n{product.name}, {product.brand}\nQuantity: {product.size}")
        
        if not product.stores:
            print("No stores available for this product")

        for store in product.stores:
            price_info = store.prices.get(product.barcode)

            if price_info is None:
                print(f" - {store.name}: Price unavailable")
                continue

            if price_info["new_price"] is None:
                print(f" - {store.name}: Price: {price_info["price"]}")  

            else:
                print(f" - {store.name}: Original Price: {price_info["price"]}" f"-New Price: {price_info["new_price"]}")
        

#display products in store
def display_store_products(store_name):
    store_found = False
    for store in Store.all_stores:
        if store.name.lower().strip() == store_name.lower().strip():
            store_found = True
            if len(store.products) == 0:
                print("Sorry, no products to display at the moment")
                return
            
            print(f"\nProducts in {store.name}:")

            for product in store.products:
                price_info = store.prices.get(product.barcode)

                if price_info is None:
                    print(f"\n - {product.name}: Price info iss unavailable")
                    continue
                
                if price_info["new_price"] is None:
                    
                    print(f"\n - {product.name}, {product.brand} - Quantity: {product.size}, Price: {price_info["price"]}")

                else:
                    print(f"\n - {product.name}, {product.brand} - Quantity: {product.size}, Original Price: {price_info["price"]} - New Price: {price_info["new_price"]}")
                return
                
    if not store_found:
        raise ValueError ("Store not found")
    
#Display store vouchers and coupons
def display_store_vouchers(store_name):
    store_found = False

    for store in Store.all_stores:
        print(f"Vouchers in {store.name}")
        if store.name.lower().strip() == store_name.lower().strip():
            store_found = True
            if len(store.vouchers) == 0:
                print("Sorry, no vouchers to display at the moment")            
            for voucher in store.vouchers:
                print(f"\n{voucher.code}\n")
                
    if not store_found:
        raise ValueError("Store not found")
        
def display_store_coupons(store_name):
    store_found = False
    for store in Store.all_stores:
        print(f"Vouchers in {store.name}")
        if store.name.lower().strip() == store_name.lower().strip():
            store_found = True
            if len(store.coupons) == 0:
                print("Sorry, no coupon to display at the moment")            
            for coupon in store.coupons:
                print(f"\n{coupon.code}\n")

            
    if not store_found:
        raise ValueError("Store not found")

def display_product(product_name):
    if len(Product.all_products) == 0:
        print("Sorry, no products to display at the moment") 

    product_found = False


    for product in Product.all_products:

        if product.name.lower().strip() == product_name.lower().strip():
            product_found = True
            print(f"Compare Prices of {product.name}")
            print(f"\n{product.name}, {product.brand}\nQuantity: {product.size}\n")

            if len(product.stores) == 0:
                print("This product is not available in any store.")
                continue

            for store in product.stores:
                price_info = store.prices.get(product.barcode)

                if price_info is None:
                    print(f"\n - {store.name}: Price unavailble")
                
                elif price_info["new_price"] is None:
                    print(f"\n - {store.name}: Price: {price_info["price"]}")
                
                else:
                    print(f"\n - {store.name}: Original Price: {price_info["price"]} - New Price {price_info["new_price"]}")
                


    if not product_found:
        raise ValueError ("Product not found")







    

        
    

    





    