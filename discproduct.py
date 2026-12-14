from products import Product

class DiscountProduct(Product):

    def __init__(self, original_price, discount_amount, discount_percentage):
        self.original_price = original_price
        self.discount_amount = discount_amount
        self.discount_percentage = discount_percentage
        self.has_discount = True

        

    