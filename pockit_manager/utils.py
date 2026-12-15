from classes.products import Product
from classes.stores import Store
from classes.vouchers import Voucher
from classes.coupon import Coupon
from pockit_manager import validation

#Adding a store:
stores = []
def add_store(name, type, image_url, website):
    name = Store(name, type, image_url, website)

    if validation.store_exists(name):
        raise ValueError("Store already exists")

    stores.append(name)

    print("Store added successfully!")



#Adding products
products = []
def add_product(name, brand, category, size, barcode, image_url, price, last_checked):
    name = Product(name, brand, category, size, barcode, image_url, price, last_checked)
    products.append(name)

    print("Product added successfully")


#Add a Voucher
def add_voucher(code, discount_value, expiry_date, description, redemption_method):
    code = Voucher(code, discount_value, expiry_date, description, redemption_method)



#Add a Coupon
def add_coupon(code, discount_value, expiry_date, minimum_spend):
    code = Coupon(code, discount_value, expiry_date, minimum_spend)



#Update product
def update_product(name, new_price, discount_amount, discount_percentage):
    if name in products:
        name.has_discount = True
        name.new_price = new_price
        name.discount_amount = discount_amount
        name.discount_percentage = discount_percentage
        print("Product updated successfully")

    print("Product cannot be found")





    