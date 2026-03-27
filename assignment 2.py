a,b,c,d,e = (input("Driver name:")), input("Destination: "), float(input("Distance: ")), float(input("Fuel consumption: ")), float(input("Fuel price: "))
fuellitres=(c*d)/100
overall = e*fuellitres
ca = ""
if c < 100:
    ca="Short trip"
if c >= 100 and c<500:
    ca="Medium trip"
if c >= 500:
    ca="Long trip"
print ("="*30)
print("Driver: " + a)
print("Destination: " + b.upper())
print("distance: ", d,  "km")
print("Fuel cost:", overall)
print("Categorie: ", ca)
print("="*30)


k=int(c/100)
for i in range (k):
    print (i*100,"km ==>", fuellitres*i*100,"tenge")



print("Destination uppercase", b.upper())
print("Destination lowercase", b.lower())
print("Lenght:", len(b))
print("Letter a count:",b.count("a")+b.count("A") )






