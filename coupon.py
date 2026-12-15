from discount import Discount

#Coupon - Child class of discount
class Coupon(Discount):
    def __init__(self, code, discount_value, expiry_date, minimum_spend):
        super().__init__(code, discount_value, expiry_date)
        self.minimum_spend = minimum_spend

    