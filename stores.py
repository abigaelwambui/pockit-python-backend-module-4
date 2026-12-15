#import vouchers
from discount import Discount

#Stores Class
class Store:
    def __init__(self, name, type, image_url, website):
        self.name = name
        self.type = type
        self.image_url = image_url
        self.website = website
        self.product = []

    def discounts(self):
        all_discounts = []
        for discount in Discount.all_discounts:
            if discount.store == self:
                all_discounts.append(discount)
                
        return all_discounts

    def assign_discount(self, discount):
        discount.store = self

    def add_product(self, product):
        self.product.append(product)
    


