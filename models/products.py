from data.db_logic import save_data
from datetime import datetime

#Products Class
class Product:
    all_products = []
    def __init__(self, name, brand, category, size, barcode, image_url):
        self.name = name
        self.brand = brand
        self.category = category
        self.size = size
        self.__barcode = barcode #Encapsulation for the barcode
        self.image_url = image_url
        Product.all_products.append(self)

        self.stores = [] #To carry all the stores the product
        

        
    

    @property
    def barcode(self): #Get the barcode as a property
        return self.__barcode

#Many to many relationship with the store
    def add_store(self, store):
        self.stores.append(store)
        store.add_product(self)

    
#Save to db.json
    def save_product(self):

        from data.db_logic import load_data

        data = load_data()

        for existing_product in data["products"]:
            if existing_product["barcode"] == self.barcode:
                existing_product["stores"] = [store.name for store in self.stores]

                with open("data/db.json", "w") as file:
                    import json
                    json.dump(data, file, indent=4)

        new_product = {
            "name": self.name, 
            "brand": self.brand,
            "category": self.category,
            "size": self.size, 
            "barcode": self.barcode,
            "image_url": self.image_url, 
            "stores": [store.name for store in self.stores]
        }

        save_data(new_product, "products")

# product1 = Product("Cooking Oil", "Rina", "Groceries", "5 litres", "6161008472935", "https://imageexample.com", "1600", "12-06-2026")
# product1.save_product()










