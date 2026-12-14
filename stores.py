#import vouchers
from vouchers import Voucher

#Stores Class
class Store:
    def __init__(self, name, type, imageUrl, website):
        self.name = name
        self.type = type
        self.imageUrl = imageUrl
        self.website = website
        self.product = []

    @property
    def name(self):
        return self.name

    def vouchers(self):
        all_vouchers = []
        for voucher in Voucher.all_vouchers:
            if voucher.store == self:
                all_vouchers.append(voucher)
                
        return all_vouchers

    def assign_voucher(self, voucher):
        voucher.store = self

    def add_product(self, product):
        self.product.append(product)
    


