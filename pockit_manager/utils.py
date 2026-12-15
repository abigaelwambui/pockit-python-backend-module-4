from products import Product
from stores import Store
from vouchers import Voucher
from coupon import Coupon
from user import User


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
def add_product(name, brand, category, size, barcode, image_url, price, last_checked):
    product = Product(name, brand, category, size, barcode, image_url, price, last_checked)
    product.save_product()

    print(f"{product} added successfully")


#Add a Voucher
def add_voucher(code, discount_value, expiry_date, description, redemption_method):
    voucher = Voucher(code, discount_value, expiry_date, description, redemption_method)
    voucher.save_voucher()

    print("Voucher added successfully!")




#Add a Coupon
def add_coupon(code, discount_value, expiry_date, minimum_spend):
    coupon = Coupon(code, discount_value, expiry_date, minimum_spend)
    coupon.save_coupon()

    print("Coupon added successfully!")    



#Update product
def update_product(name, new_price, discount_amount, discount_percentage):
    if name in products:
        name.has_discount = True
        name.new_price = new_price
        name.discount_amount = discount_amount
        name.discount_percentage = discount_percentage
        print("Product updated successfully")

    print("Product cannot be found")





    