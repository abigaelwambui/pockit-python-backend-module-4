from models.discount import Discount
from data.db_logic import save_data

#Coupon - Child class of discount
class Coupon(Discount):
    all_coupons = []
    def __init__(self, code, discount_value, expiry_date, minimum_spend):
        super().__init__(code, discount_value, expiry_date)
        self.minimum_spend = minimum_spend
        self._store = None
        Coupon.all_coupons.append(self)

    @property
    def store(self):
        return self._store

    @store.setter
    def store(self, value):
        self._store = value

    def save_coupon(self):
        new_coupon = {
            "code": self.code, 
            "discount_value": self.discount_value, 
            "expiry_date": self.expiry_date,
            "minimum_spend": self.minimum_spend, 
        }

        save_data(new_coupon, "coupons")
 