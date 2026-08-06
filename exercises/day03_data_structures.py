
# 1. Sipariş Verilerini List Yapısı İçinde Sözlükler (dict) Olarak Modelleme
orders = [
    {"order_id": 1001, "customer": "Ahmet", "product": "Kulaklık", "qty": 2, "price": 1250.0},
    {"order_id": 1002, "customer": "Ayşe", "product": "Klavyeler", "qty": 1, "price": 2100.0},
    {"order_id": 1003, "customer": "Ahmet", "product": "Mouse", "qty": 3, "price": 450.0},
    {"order_id": 1004, "customer": "Mehmet", "product": "Kulaklık", "qty": 1, "price": 1250.0}
]

# 2. Belirli Bir Elemana ve Alana Erişim
print("İlk Siparişin Müşterisi:", orders[0]["customer"])
print("İkinci Siparişin Ürün Adı:", orders[1]["product"])

# 3. Yeni Sipariş Ekleme (append)
new_order = {"order_id": 1005, "customer": "Canan", "product": "Monitör", "qty": 1, "price": 5400.0}
orders.append(new_order)

print(f"Toplam Sipariş Sayısı: {len(orders)}")

customers = {orders[0]["customer"],orders[1]["customer"], orders[2]["customer"],orders[3]["customer"], orders[4]["customer"]}
print(customers)

# İlk siparişe (0. indeksteki sözlüğe) "status" anahtarını ve değerini ekliyoruz:
orders[0]["status"] = "Kargolandı"

# Kontrol etmek için ilk siparişi yazdıralım:
print("Güncellenmiş İlk Sipariş:")
print(orders[0])
print(orders[1])