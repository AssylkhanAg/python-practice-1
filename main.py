driver = input("Enter driver name: ")
d = float(input("Enter distance (km): "))
con = float(input("Enter fuel consumption (L/100km): "))
fp = float(input("Enter fuel price (KZT/L): "))

need = (d * con) / 100

cost = need * fp

per_km = cost / d

print("=" * 30)
print("ROAD TRIP SUMMARY")
print("=" * 30)

print("Driver  :", driver)
print("Distance  :", d, "km")
print("Consumption  :", con, "L/100km")
print("Fuel price  :", fp, "KZT/L")

print("-" * 30)

print("Litres needed:", need, "L")
print("Fuel cost    :", cost, "KZT")
print("Cost per km  :", per_km, "KZT")

print("=" * 30)

print("Trip longer than 300 km:", d > 300)
print("Fuel cost above 5000 KZT:", cost > 5000)