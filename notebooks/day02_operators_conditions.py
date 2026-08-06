
product = "Kablosuz Kulaklık"
unit_price = 750
quantity = 10
unit_cost = 480
sales_target = 12000

revenue = unit_price * quantity
total_cost = unit_cost * quantity
profit = revenue - total_cost
profit_margin = profit  / revenue * 100

print(f"Ürün: {product}")
print(f"Gelir: {revenue} TL")
print(f"Toplam maliyet: {total_cost} TL")
print(f"Kâr: {profit} TL")
print(f"Kâr marjı: %{profit_margin:.1f}")

if revenue >= sales_target and profit_margin >= 20:
    print("Satış hedefi karşılandı ve kârlılık güçlü.")
elif revenue >= sales_target:
    print("Satış hedefi karşılandı fakat kâr marjı düşük.")
elif profit > 0:
    print("Ürün kârlı fakat satış hedefinin altında.")
else:
    print("Ürün zarar ediyor.")

target_reached = revenue >= sales_target
profitable = profit > 0
high_margin = profit_margin >= 30

print("Hedef karşılandı mı?", target_reached)
print("Ürün kârlı mı?", profitable)
print("Kâr marjı yüksek mi?", high_margin)

if target_reached or high_margin:
    print("Ürün yönetimin dikkatini hak ediyor.")

if profitable and high_margin:
    print("Ürün güçlü bir kârlılığa sahip.")

if not target_reached:
    print("Satış hedefi henüz karşılanmadı.")

    low_sales = revenue < sales_target

if not profitable:
    print("Ürün zarar ediyor: fiyat veya maliyet incelenmeli.")
elif low_sales:
    print("Ürün kârlı, fakat satış artırılmalı.")
else:
    print("Ürün hedefini karşılıyor.")



products = [
    ["Kablosuz Kulaklık", 750, 10, 480],
    ["Akıllı Saat", 2500, 8, 1800],
    ["Telefon Kılıfı", 300, 50, 110]
]

sales_target = 12000

for product in products:
    product_name = product[0]
    unit_price = product[1]
    quantity = product[2]
    unit_cost = product[3]

    revenue = unit_price * quantity
    total_cost = unit_cost * quantity
    profit = revenue - total_cost
    profit_margin = profit / revenue * 100

    print(f"\nÜrün: {product_name}")
    print(f"Gelir: {revenue} TL")
    print(f"Kâr marjı: %{profit_margin:.1f}")

    if revenue >= sales_target and profit_margin >= 20:
        print("→ Hedef karşılandı, kârlılık güçlü.")
    elif revenue >= sales_target:
        print("→ Hedef karşılandı, fakat kâr marjı düşük.")
    elif profit > 0:
        print("→ Ürün kârlı, fakat satış artırılmalı.")
    else:
        print("→ Ürün zarar ediyor.")