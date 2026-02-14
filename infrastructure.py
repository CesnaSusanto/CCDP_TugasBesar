from abc import ABC, abstractmethod

# CREATIONAL 1: SINGLETON
class InventoryDatabase:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(InventoryDatabase, cls).__new__(cls)
            cls._instance.products = []
            cls._instance.users = []
        return cls._instance

# STRUCTURAL 1: ADAPTER (Pengganti Proxy)
class TargetPaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount_in_rupiah: float) -> bool:
        pass

class LegacyPaymentGateway:
    """Sistem pihak ketiga yang jadul, hanya menerima format sen (cents)."""
    def execute_transaction(self, amount_in_cents: int, currency: str) -> bool:
        print(f"[Legacy API] Memproses transaksi eksternal: {amount_in_cents} cents ({currency})")
        return True

class PaymentAdapter(TargetPaymentProcessor):
    def __init__(self, legacy_gateway: LegacyPaymentGateway):
        self.legacy_gateway = legacy_gateway

    def process_payment(self, amount_in_rupiah: float) -> bool:
        amount_in_cents = int(amount_in_rupiah * 100)
        print(f"[Adapter] Menerjemahkan Rp{amount_in_rupiah} menjadi {amount_in_cents} cents.")
        return self.legacy_gateway.execute_transaction(amount_in_cents, "IDR")