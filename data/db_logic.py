#Save data to db.json

import json
from pathlib import Path

def save_data(new_object, variable):
    db_path = Path("data/db.json")

    with open (db_path, "r") as file:
        data = json.load(file)

    data[variable].append(new_object)

    with open (db_path, "w") as file:
        json.dump(data, file, indent=4)

#to load data
def load_data():
    db_path = Path("data/db.json")
    
    with open (db_path, "r") as file:
        return json.load(file)



def load_stores_and_products():
    from models.stores import Store
    from models.products import Product

    data = load_data()
    Store.all_stores.clear()
    Product.all_products.clear()

    #load store data
    for store_data in data["stores"]:
        store = Store(store_data["name"], store_data["type"], store_data["image_url"], store_data["website"])

        #Load this store's product prices
        store.prices = store_data.get("prices", {})

    #load products data
    for product_data in data["products"]:
        product = Product(product_data["name"], product_data["brand"], product_data["category"], product_data["size"], product_data["barcode"], product_data["image_url"])


        for store_name in product_data.get("stores", []):
            for store in Store.all_stores:
                if store.name.lower().strip() == store_name.lower().strip():
                    product.add_store(store)
                    break

#update data in json
def update_data(variable, identifier, value, updates):
    data = load_data()

    for item in data[variable]:
        if item[identifier] == value:
            item.update(updates)

            with open (Path("data/db.json"), "w") as file:
                json.dump(data, file, indent=4)

            return True
    raise ValueError("Could not find the record to update")


    




