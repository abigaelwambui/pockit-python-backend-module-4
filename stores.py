#import vouchers
from vouchers import Voucher
from coupon import Coupon
import json
from pathlib import Path

#Stores Class
class Store:
    def __init__(self, name, type, image_url, website):
        self.name = name
        self.type = type
        self.image_url = image_url
        self.website = website
        self.products = []

    @property
    def vouchers(self):
        all_vouchers = []
        for voucher in Voucher.all_vouchers:
            if voucher.store == self:
                all_vouchers.append(voucher)
                
        return all_vouchers

    def add_voucher(self, discount):
        discount.store = self

    @property
    def coupons(self):
        all_coupons = []
        for coupon in Coupon :
            if coupon.store == self:
                all_coupons.append(self)

    def add_product(self, product):
        self.products.append(product)

    def save_store(self):
        pass
    
    


