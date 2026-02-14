# main.py
from application import InventoryFacade, ShowCatalogCommand, CheckoutCommand
from products import AlertSystem, Category, ProductLeaf
from discount import DiscountDecorator


def main():
    # Inisialisasi Sistem
    facade = InventoryFacade()
    admin, products = facade.setup_mock_data()
    laptop, mouse = products[0], products[1]
    
    # Pasang Observer ke Laptop
    alert_sys = AlertSystem()
    laptop.attach(alert_sys)

    # Siapkan Pohon Katalog (Composite)
    root_catalog = Category(0, "Katalog Induk")
    cat_elektronik = Category(1, "Elektronik & Gadget")
    cat_aksesoris = Category(2, "Aksesoris Komputer")
    
    cat_elektronik.add(ProductLeaf(laptop))
    cat_aksesoris.add(ProductLeaf(mouse))
    
    root_catalog.add(cat_elektronik)
    root_catalog.add(cat_aksesoris)

    # Loop Interaktif
    while True:
        print("\n" + "="*30)
        print("SISTEM MANAJEMEN INVENTARIS")
        print("="*30)
        print("1. Lihat Semua Katalog Produk (Composite)")
        print("2. Beli 2 Laptop Gaming (Facade, Builder, Adapter, Strategy, State, Observer)")
        print("3. Cek Harga Flash Sale Mouse - Diskon 50% (Decorator)")
        print("0. Keluar Aplikasi")
        pilihan = input("Pilih menu (0-3): ")

        if pilihan == '1':
            ShowCatalogCommand(root_catalog).execute()
            
        elif pilihan == '2':
            if laptop.currentStockOnHand >= 2:
                CheckoutCommand(facade, laptop, 2).execute()
            else:
                print("Maaf, stok tidak mencukupi!")
                
        elif pilihan == '3':
            # Menerapkan Decorator secara on-the-fly
            mouse_diskon = DiscountDecorator(mouse, 50) 
            print(f"\nHarga Normal Mouse: Rp{mouse.sellingPrice:,.2f}")
            print(f"Harga Flash Sale (50%): Rp{mouse_diskon.sellingPrice:,.2f}")
            
        elif pilihan == '0':
            print("Sistem ditutup. Sampai jumpa!")
            break
            
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()