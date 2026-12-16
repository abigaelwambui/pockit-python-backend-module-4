class Discount:
    def __init__(self, code, discount_value, expiry_date):
        self.__code = code
        self._discount_value =discount_value
        self.expiry_date = expiry_date
       
    @property
    def code(self):
        return self.__code

    @property
    def discount_value(self):
        return self._discount_value

    def calculate_discount(self, price):
        percentage = self._discount_value / 100
        discount = price * percentage

        return discount