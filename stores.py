#import vouchers
from vouchers import Voucher

#Stores Class
class Store:
    def __init__(self, name, type, imageUrl, website):
        self.name = name
        self.type = type
        self.imageUrl = imageUrl
        self.website = website



    @property
    def name(self):
        return self.name
    


