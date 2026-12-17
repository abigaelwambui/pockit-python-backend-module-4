from data.db_logic import save_data
from datetime import datetime

#Products Class
class Product:
    all_products = []
    def __init__(self, name, brand, category, size, barcode, image_url, price):
        self.name = name
        self.brand = brand
        self.category = category
        self.size = size
        self.__barcode = barcode #Encapsulation for the barcode
        self.image_url = image_url
        self.price = price
        self.last_checked = datetime.now().strftime("%d/%m/YY, %H:%M:%S")
        self.has_discount = False
        self.new_price = None
        self.discount_amount = None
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

        new_product = {
            "name": self.name, 
            "brand": self.brand,
            "category": self.category,
            "size": self.size, 
            "barcode": self.barcode,
            "image_url": self.image_url, 
            "price": self.price, 
            "last_checked": self.last_checked,
            "has_discount": False,
            "new_price": None,
            "discount_amount": None,
            "stores": [store.name for store in self.stores]
        }

        save_data(new_product, "products")

# product1 = Product("Cooking Oil", "Rina", "Groceries", "5 litres", "6161008472935", "https://imageexample.com", "1600", "12-06-2026")
# product1.save_product()










