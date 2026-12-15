from stores import Store

#Products Class
class Product:
    def __init__(self, name, brand, category, size, barcode, image_url, price, last_checked):
        self.name = name
        self.brand = brand
        self.category = category
        self.size = size
        self.__barcode = barcode #Encapsulation for the barcode
        self.image_url = image_url
        self.price = price
        self.last_checked = last_checked
        self.has_discount = False
        self.new_price = None
        self.discount_amount = None
        self.discount_percentage = None

        self.stores = [] #To carry all the stores the product

        
    

    @property
    def barcode(self): #Get the barcode as a property
        return self.__barcode

#Many to many relationship with the store
    def add_store(self, store):
        self.stores.append(store)
        store.add_product(self)











