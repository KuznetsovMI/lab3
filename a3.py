data = input().split()
prev = int(data[0])
curr = int(data[1])

if curr >= prev:
    used = curr - prev
else:
    used = (10000 - prev) + curr
if used <= 300:
    cost = 21
elif used <= 600:
    cost = 21 + (used - 300) * 0.06
elif used <= 800:
    cost = 21 + 300 * 0.06 + (used - 600) * 0.04
else:
    cost = 21 + 300 * 0.06 + 200 * 0.04 + (used - 800) * 0.025
avg_price = cost / used

cost_rounded = round(cost, 2)
avg_rounded = round(avg_price, 2)

print("Предыдущее Текущее Использовано К оплате Ср. цена")
print("m^3", prev, curr, used, round(cost, 2), round(avg_price, 2))