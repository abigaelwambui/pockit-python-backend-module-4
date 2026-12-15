from products import Product

class DiscountProduct(Product):

    def __init__(self,name, brand, category, size, barcode, image_url, price, last_checked, new_price, discount_amount, discount_percentage):
        super().__init__(name, brand, category, size, barcode, image_url, price, last_checked)
        self.new_price = new_price
        self.discount_amount = discount_amount
        self.discount_percentage = discount_percentage
        self.has_discount = True

product1 = DiscountProduct()       

    