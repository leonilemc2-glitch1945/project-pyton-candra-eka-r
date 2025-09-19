
inventaris = [
    {"nama": "laptop", "stok": 5, "harga": 7500000},
    {"nama": "mouse", "stok": 20, "harga": 150000},
]

def tampilkan_produk():
    print("\n=== Daftar Produk ===")
    for produk in inventaris:
        print(f"{produk['nama']} - Stok: {produk['stok']} - Harga: Rp{produk['harga']}")
tampilkan_produk()

def tambah_produk(nama, stok, harga):
    inventaris.append({"nama": nama, "stok": stok, "harga": harga})
    print(f"\nProduk '{nama}' berhasil ditambahkan!")

tambah_produk("Keyboard", 10, 300000) 

tampilkan_produk() 
