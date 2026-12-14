#Products Class
class Product:
    def __init__(self, name, brand, category, size, barcode, image_url, price, last_checked):
        self.name = name
        self.brand = brand
        self.category = category
        self.size = size
        self.__barcode = barcode
        self.image_url = image_url
        self.price = price
        self.last_checked = last_checked
        self.store = []

    @property
    def barcode(self):
        return self.__barcode



products = {}

def create_product():
    name = input("Please enter product name: ")
    brand = input("Please enter product brand: ")
    category = input("Please enter product category: ")
    size = input("Please enter product size: ")
    barcode = input("Please enter product barcode: ")
    image_url = input("Please enter product image_url: ")
    price = input("Please enter product price: ")
    last_checked = input("Please enter when product was last checked: ")

    product = Product(name, brand, category, size, barcode, image_url, price, last_checked)

    products[barcode] = product
    return product

create_product()
print(products)



