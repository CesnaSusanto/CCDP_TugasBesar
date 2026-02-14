from abc import ABC, abstractmethod
import copy

# BEHAVIORAL 1: OBSERVER
class StockObserver(ABC):
    @abstractmethod
    def update(self, product): pass

class AlertSystem(StockObserver):
    def update(self, product):
        if product.currentStockOnHand < 5:
            print(f"[Observer Alert] PERINGATAN! Stok {product.name} kritis: sisa {product.currentStockOnHand}")

# CREATIONAL 3: PROTOTYPE
class Product:
    def __init__(self, id, sku, name, desc, cost, price, stock):
        self.id = id
        self.sku = sku
        self.name = name
        self.description = desc
        self.costPrice = cost
        self.sellingPrice = price
        self.currentStockOnHand = stock
        self._observers = [] 

    def clone(self):
        return copy.deepcopy(self)
        
    def adjustStock(self, qty):
        self.currentStockOnHand += qty
        self.notify_observers()

    def attach(self, observer): 
        self._observers.append(observer)
        
    def notify_observers(self):
        for obs in self._observers: 
            obs.update(self)

# STRUCTURAL 3: COMPOSITE
class CatalogComponent(ABC):
    @abstractmethod
    def display(self, indent=0): pass

class Category(CatalogComponent):
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.children = []
        
    def add(self, component): 
        self.children.append(component)
        
    def display(self, indent=0):
        print(" " * indent + f"+ Kategori: {self.name}")
        for child in self.children: 
            child.display(indent + 2)

class ProductLeaf(CatalogComponent):
    def __init__(self, product): 
        self.product = product
        
    def display(self, indent=0):
        print(" " * indent + f"- Produk: {self.product.name} | Harga: Rp{self.product.sellingPrice} | Stok: {self.product.currentStockOnHand}")