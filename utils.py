from products import Product
from stores import Store
from vouchers import Voucher
from discproduct import DiscountProduct

#Adding a store:
stores = []
def add_store(name, type, image_url, website):
    name = Store(name, type, image_url, website)
    stores.append(name)

    # for store in stores:
    #     print(store.name)
    #     print(store.type)
    #     print(store.image_url)
    #     print(store.website)
    print("Store added successfully!")

# add_store("Naivas", "Sunflower Oil", "https://example.com", "https://website.com")

#Adding products
products = []
def add_product(name, brand, category, size, barcode, image_url, price, last_checked):
    name = Product(name, brand, category, size, barcode, image_url, price, last_checked)
    products.append(name)

    # for product in products:
    #     print(product.name)
    #     print(product.brand)
    #     print(product.category)
    #     print(product.size)
    #     print(product.barcode)
    #     print(product.image_url)
    #     print(product.price)
    #     print(product.last_checked)

    print("Product added successfully")

# add_product("Cooking oil","Rina", "Groceries", "5 litres", "56790-0", "https://example.com", "1800", "12-11-2026")
    


