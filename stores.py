#import vouchers
from vouchers import Voucher
from coupon import Coupon
import data.db_logic

#Stores Class
class Store:
    all_stores = []
    def __init__(self, name, type, image_url, website):
        self.name = name
        self.type = type
        self.image_url = image_url
        self.website = website
        self.products = []
        Store.all_stores.append(self)

    @property
    def vouchers(self):
        all_vouchers = []
        for voucher in Voucher.all_vouchers:
            if voucher.store == self:
                all_vouchers.append(voucher)
                
        return all_vouchers

    def add_voucher(self, voucher):
        voucher.store = self

    @property
    def coupons(self):
        all_coupons = []
        for coupon in Coupon :
            if coupon.store == self:
                all_coupons.append(self)
        return all_coupons
    
    def add_coupon(self, coupon):
        coupon.store = self

    def add_product(self, product):
        self.products.append(product)

    def save_store(self):
        new_store = {
            "name": self.name, 
            "type": self.type, 
            "image_url": self.image_url, 
            "website": self.website
        }

        data.db_logic.save_data(new_store, "stores")


store1 = Store("Naivas", "Supermarket", "https://example.com", "https://website.com")
store1.save_store()

    


