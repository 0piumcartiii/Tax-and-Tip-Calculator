#Benjamin Gonzales
#CH2 Practice Prg3
#Calculate the total meal cost with tax and tip

meal_cost = float(input("Enter the cost of your meal: "))    

TAX_RATE = 0.067
TIP_RATE = 0.15

tax = meal_cost * TAX_RATE
tip = meal_cost * TIP_RATE
total = meal_cost + tax + tip

print("Alfred Packer Cafe")
print("Cost of meal:", meal_cost)
print("Tax:", format(tax, ".2f"))
print("Tip:", format(tip, ".2f"))
print("Total Due:", format(total, ".2f"))
