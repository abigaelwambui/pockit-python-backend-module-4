#Voucher class
class Voucher:
    all_vouchers = []

    def __init__(self, code, description, minimum_spend, expires_at, is_redeemable, is_available):
        self.__code = code
        self.description = description
        self.minimum_spend = minimum_spend
        self.expires_at = expires_at
        self.is_redeemable = is_redeemable
        self.is_available = is_available
        self.store = None
        Voucher.all_vouchers.append(self)

    @property
    def store(self):
        return self.store

    @store.setter
    def store(self, value):
        self.store = value

    @property
    def code(self):
        return self.__code