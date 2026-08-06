# 1. Sipariş Listemiz
orders = [
    {"order_id": 1001, "customer": "Ahmet", "product": "Kulaklık", "qty": 2, "price": 1250.0},
    {"order_id": 1002, "customer": "Ayşe", "product": "Klavye", "qty": 1, "price": 2100.0},
    {"order_id": 1003, "customer": "Ahmet", "product": "Mouse", "qty": 3, "price": 450.0},
    {"order_id": 1004, "customer": "Mehmet", "product": "Kulaklık", "qty": 1, "price": 1250.0},
    {"order_id": 1005, "customer": "Canan", "product": "Monitör", "qty": 1, "price": 5400.0}
]

# 2. Döngü ile Toplam Gelir ve Adet Hesaplama
total_revenue = 0.0
total_items_sold = 0

for order in orders:
    order_total = order["qty"] * order["price"]
    total_revenue += order_total
    total_items_sold += order["qty"]

# 3. Ortalama Sipariş Değeri (AOV - Average Order Value)
aov = total_revenue / len(orders)

print(f"Toplam Gelir: {total_revenue:,.2f} TL")
print(f"Satılan Toplam Ürün Adedi: {total_items_sold}")
print(f"Ortalama Sipariş Tutarı (AOV): {aov:,.2f} TL")

# Büyük Siparişleri Filtreleme: Döngünün içine bir if ekleyerek tutarı (qty * price) 2000 TL ve üzeri olan siparişlerin sadece müşteri adını ve tutarını ekrana yazdır.

print("\nBüyük Siparişler:")

for order in orders:
    order_total = order["qty"] * order["price"]

    if order_total >= 2000:
        print(f'{order["customer"]}: {order_total:,.2f} TL')