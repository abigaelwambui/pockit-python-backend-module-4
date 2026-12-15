class Discount:
    all_discounts = []
    def __init__(self, code, discount_value, expiry_date):
        self.__code = code
        self.discount_value =discount_value
        self.expiry_date = expiry_date
        self.store = None
        Discount.all_discounts.append(self)

    @property
    def store(self):
        return self.store

    @store.setter
    def store(self, value):
        self.store = value

    @property
    def code(self):
        return self.__code