from classes.discount import Discount
from data.db_logic import save_data

#Voucher class- Child class of Discount
class Voucher (Discount):
    all_vouchers = []

    def __init__(self, code, discount_value, expiry_date, description, redemption_method):
        super().__init__(code, discount_value, expiry_date)
        self.description = description
        self.redemption_method = redemption_method
        self._store = None
        Voucher.all_vouchers.append(self)

    @property
    def store(self):
        return self._store

    @store.setter
    def store(self, value):
        self._store = value
    def save_voucher(self):
        new_voucher = {
            "code": self.code, 
            "discount_value": self.discount_value, 
            "expiry_date": self.expiry_date,
            "description": self.description, 
            "redemption_method": self.redemption_method
        }

        save_data(new_voucher, "vouchers")
    


