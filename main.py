#VARIANT B
a,b,c,d=input("Enter driver name: "), float(input("Enter distance in km:")), float(input("Enter fuel consumption per 100 km in litres: ")),float(input("Fuel price per litre in KZT:"))
litresneed=(b*c)/100
cost=litresneed*d
costforkm=cost/b
print("=" * 30)
print("ROAD TRIP SUMMARY")
print("=" * 30)
print("Driver :", a)
print("Distance :", b, "km")
print("Consumption :", c, "L/100km")
print("Fuel price :", d, "KZT/L")
print("-" * 30)
print("Litres needed:", litresneed, "L")
print("Fuel cost :", cost, "KZT")
print("Cost per km :", costforkm, "KZT")
print("=" * 30)
print("Trip longer than 300 km:", b > 300)
print("Fuel cost above 5000 KZT:", cost > 5000)



