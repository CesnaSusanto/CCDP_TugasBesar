from abc import ABC, abstractmethod
# BEHAVIORAL 3: STRATEGY
class TaxStrategy(ABC):
    @abstractmethod
    def calculate_tax(self, amount): pass

class StandardTax(TaxStrategy):
    def calculate_tax(self, amount): 
        return amount * 0.11 # PPN 11%

class OrderProcessor:
    def __init__(self, tax_strategy: TaxStrategy):
        self.tax_strategy = tax_strategy
        
    def process_total(self, order):
        tax = self.tax_strategy.calculate_tax(order.totalAmount)
        return order.totalAmount + tax