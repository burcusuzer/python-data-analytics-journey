# 1. Değişken Tanımlamaları
product_name = "Kablosuz Kulaklık"
unit_price = 1250.00   # float
quantity_sold = 85     # int
unit_cost = 780.50     # float
is_campaign_active = True # bool

# 2. Veri Tiplerini Kontrol Etme
print("Fiyat Veri Tipi:", type(unit_price))
print("Adet Veri Tipi:", type(quantity_sold))

# 3. Finansal Hesaplamalar (Revenue, Cost, Profit)
revenue = unit_price * quantity_sold
cost = unit_cost * quantity_sold
profit = revenue - cost
profit_margin = profit * 100 / revenue

# 4. Sonuçları Yazdırma
print("--- SATIŞ VE KÂR ÖZETİ ---")
print("Ürün:", product_name)
print("Toplam Gelir (Revenue):", revenue)
print("Toplam Maliyet (Cost):", cost)
print("Net Kâr (Profit):", profit)
print("Kar Marjin (Profit Margin): %", profit_margin)

print(f"{product_name} ürününün toplam karı {profit} TL, kar marjı ise %{profit_margin:.1f} 'dir")

