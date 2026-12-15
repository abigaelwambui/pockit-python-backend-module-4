from discount import Discount

#Voucher class- Child class of Discount
class Voucher (Discount):
    all_vouchers = []

    def __init__(self, code, discount_value, expiry_date, store, description, redemption_method):
        super().__init__(code, discount_value, expiry_date, store)
        self.description = description
        self.redemption_method = redemption_method


