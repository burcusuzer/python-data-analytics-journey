# 1. Girdi Verileri (SQL/BI dünyasındaki bir satış satırı gibi düşünebilirsin)
sales_amount = float(input("Enter Sales Amount: "))
target_amount = float(input("Enter Target Amount: ")) 
profit_margin = 0.18  # %18
product_sku = "CAT-ELEC-883"

# 2. String Metodu ile Kategori Kontrolü
is_electronics = product_sku.startswith("CAT-ELEC")

# 3. Koşullu Performans Değerlendirmesi
if sales_amount >= target_amount * 1.5:
    performance_status = "Efsanevi Satış! Prim Hakedildi 🚀"
elif sales_amount >= target_amount and profit_margin >= 0.20:
    performance_status = "Güçlü (Hedef Aşıldı & Yüksek Marj)"
elif sales_amount >= target_amount and profit_margin < 0.20:
    performance_status = "Hedefte (Düşük Marj)"
elif sales_amount < target_amount and sales_amount >= (target_amount * 0.80):
    performance_status = "Kritik (Hedefe Yakın)"
else:
    performance_status = "Düşük Performans"

# 4. Çıktı
print(f"Ürün SKU: {product_sku}")
print(f"Elektronik Kategorisi mi?: {is_electronics}")
print(f"Satış Durumu: {performance_status}")
