#practice1
driver = input("Enter driver name: ")
dest = input("Enter destination: ")
d = float(input("Enter distance (km): "))
con = float(input("Enter fuel consumption (L/100km): "))
price = float(input("Enter fuel price (KZT/L): "))

need = (d * con) / 100
cost = need * price
per_km = cost / d

print()
print("=" * 30)
print("Driver :", driver)
print("Destination :", dest.upper())
print("Distance :", d, "km")
print("Fuel cost :", cost, "KZT", )

#B1
if d < 100:
    cat = "Short trip"
elif 100 <= d and d < 500:
    cat = "Medium trip"
else:
    cat = "Long trip"

print("Category:", cat)
print("=" * 30)

#B2
print("Cost breakdown:")

for i in range(100, int(d) + 1, 100):
    current_cost = i * per_km
    print(i, "km ->", current_cost, "KZT")

print("=" * 30)

#B3
print("Destination uppercase:", dest.upper())
print("Destination lowercase:", dest.lower())
print("Length:", len(dest))

a_count = dest.lower().count('a')
print("Letter 'a' count:", a_count)