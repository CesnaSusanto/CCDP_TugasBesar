# domain_sales.py
from abc import ABC, abstractmethod
from datetime import datetime

class SalesLineItem:
    def __init__(self, id, qty, price_snapshot, product):
        self.id = id
        self.quantity = qty
        self.unitPriceSnapshot = price_snapshot
        self.subTotal = qty * price_snapshot
        self.product = product

class SalesOrder:
    def __init__(self, id, ref_num):
        self.id = id
        self.referenceNumber = ref_num
        self.orderDate = datetime.now()
        self.totalAmount = 0.0
        self.items = []
        self._state = DraftState(self) 

    def finalizeOrder(self):
        self._state.finalize()

# BEHAVIORAL 2: STATE
class OrderState(ABC):
    def __init__(self, order): 
        self.order = order
    @abstractmethod
    def finalize(self): pass

class DraftState(OrderState):
    def finalize(self):
        print("[State] Pesanan diverifikasi. Mengubah status ke 'Confirmed'.")
        self.order._state = ConfirmedState(self.order)

class ConfirmedState(OrderState):
    def finalize(self):
        print("[State] DITOLAK: Pesanan sudah berstatus Final dan tidak dapat diubah lagi.")

# CREATIONAL 4: BUILDER
class SalesOrderBuilder:
    def __init__(self, order_id, ref_num):
        self.order = SalesOrder(order_id, ref_num)
        
    def add_item(self, product, qty):
        item = SalesLineItem(len(self.order.items)+1, qty, product.sellingPrice, product)
        self.order.items.append(item)
        self.order.totalAmount += item.subTotal
        return self
        
    def build(self):
        return self.order

