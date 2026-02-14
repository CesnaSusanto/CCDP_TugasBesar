# STRUCTURAL 2: DECORATOR
class DiscountDecorator:
    def __init__(self, product, discount_percent):
        self._product = product
        self._discount = discount_percent
    
    @property
    def sellingPrice(self):
        return self._product.sellingPrice * (1 - self._discount / 100)
    
    def __getattr__(self, name):
        return getattr(self._product, name)
