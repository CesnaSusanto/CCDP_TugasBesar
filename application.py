# application.py
from abc import ABC, abstractmethod
from infrastructure import InventoryDatabase, LegacyPaymentGateway, PaymentAdapter
from user import UserFactory
from products import Product
from sales import SalesOrderBuilder
from tax import OrderProcessor, StandardTax

# STRUCTURAL 4: FACADE
class InventoryFacade:
    def __init__(self):
        self.db = InventoryDatabase()
    
    def setup_mock_data(self):
        admin = UserFactory.create_user(1, "admin_utama", "hash123", "Admin")
        p1 = Product(1, "SKU-LAP", "Laptop Gaming", "Core i7, RTX 4060", 10000000, 15000000, 6)
        p2 = Product(2, "SKU-MOU", "Mouse Wireless", "Ergonomic 2.4GHz", 100000, 250000, 50)
        self.db.products.extend([p1, p2])
        self.db.users.append(admin)
        return admin, self.db.products

    def process_checkout(self, product, qty):
        # 1. Bangun pesanan (Builder)
        builder = SalesOrderBuilder(1, "INV-2026-001")
        order = builder.add_item(product, qty).build()
        
        # 2. Hitung pajak (Strategy)
        processor = OrderProcessor(StandardTax())
        grand_total = processor.process_total(order)
        
        # 3. Proses Pembayaran (Adapter)
        legacy_api = LegacyPaymentGateway()
        payment_processor = PaymentAdapter(legacy_api)
        is_paid = payment_processor.process_payment(grand_total)
        
        if is_paid:
            # 4. Finalisasi pesanan (State)
            order.finalizeOrder()
            # 5. Kurangi stok (memicu Observer jika stok rendah)
            product.adjustStock(-qty)
            return grand_total
        return 0

# BEHAVIORAL 4: COMMAND
class Command(ABC):
    @abstractmethod
    def execute(self): pass

class ShowCatalogCommand(Command):
    def __init__(self, catalog_root): 
        self.catalog_root = catalog_root
        
    def execute(self):
        print("\n=== KATALOG SISTEM ===")
        self.catalog_root.display()

class CheckoutCommand(Command):
    def __init__(self, facade, product, qty):
        self.facade = facade
        self.product = product
        self.qty = qty
        
    def execute(self):
        print(f"\nMemproses pembelian {self.qty}x {self.product.name}...")
        total_paid = self.facade.process_checkout(self.product, self.qty)
        if total_paid > 0:
            print(f"[Command] Transaksi SUKSES! Grand Total (Inc. Tax): Rp{total_paid:,.2f}")