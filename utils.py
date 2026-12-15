# from products import Product
from stores import Store
# from vouchers import Voucher
# from discproduct import DiscountProduct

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