Travel_counter = 34
Checked_security = True
Plane = "Sun-wing"
Baggage_weight = 23.5 
Flight_Cost = 2000
Passengers = 4

print("Times traveled:", Travel_counter)
print("Security check in complete?:", Checked_security)
print("Plane:", Plane)
print("Weight of luggage:", Baggage_weight)
print("Cost of flight:", Flight_Cost)
print("Passengers amount:", Passengers)

print(type(Travel_counter))
print(type(Checked_security))
print(type(Plane))
print(type(Baggage_weight))
print(type(Flight_Cost))
print(type(Passengers))

Total_Cost = Flight_Cost * Passengers
print("Total cost of flight:$", Total_Cost)
print("Covid prices:$", Total_Cost-2000)
print("Inflation proces:$", Total_Cost * 2)

price_a = 5900
price_b = 26000
print("Before price_a:",price_a,"and","Before prace_b;",price_b)
Switch = price_a
price_a = price_b
price_b = Switch
print("After price_a:",price_a,"and","After prace_b;",price_b)

print("is price under $8000:", Flight_Cost<8000)
print("is the cost equal to $8000:", Flight_Cost==8000)
print("is the covid prices less than $3000:",Flight_Cost - 2000 > 4000)
