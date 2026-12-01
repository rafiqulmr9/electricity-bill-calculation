name = input("Enter Customer Name: ")
units = float(input("Enter Total Units: "))

if units < 0:
    print("Invalid input. Unit value can not be negative.")

elif units == 0:
    rate = 0
    bill = units * rate
    demand_charge = 50
    subtotal = bill + demand_charge
    vat = subtotal * 5 / 100
    total_bill = subtotal + vat

elif units >= 1 and units <= 75:
    rate = 5
    bill = units * rate

elif units >= 76 and units <= 200:
    rate = 7
    bill = (75 * 5) + ((units - 75) * rate)

elif units >= 201 and units <= 300:
    rate = 8
    bill = (75 * 5) + (125 * 7) + ((units - 200) * rate)

elif units > 300:
    rate = 10
    bill = (75 * 5) + (125 * 7) + (100 * 8) + ((units - 300) * rate)

if units > 0:
    demand_charge = 50

    subtotal = bill + demand_charge
    vat = subtotal * 5 / 100
    total_bill = subtotal + vat

    print("Unit Rate:")
    print("1 to 75 units = 5 TK per unit")
    print("76 to 200 units = 7 TK per unit")
    print("201 to 300 units = 8 TK per unit")
    print("Above 300 units = 10 TK per unit")

    print(f"Customer Name: {name}")
    print(f"Total Units: {units}")
    print(f"Electricity Bill: {bill:.2f} Taka")
    print(f"Demand Charge: {demand_charge} Taka")
    print(f"VAT: {vat:.2f} Taka")
    print(f"Total Bill: {total_bill:.2f} Taka")

elif units == 0:
    print("Unit Rate:")
    print("1 to 75 units = 5 TK per unit")
    print("76 to 200 units = 7 TK per unit")
    print("201 to 300 units = 8 TK per unit")
    print("Above 300 units = 10 TK per unit")

    print(f"Customer Name: {name}")
    print(f"Total Units: {units}")
    print(f"Electricity Bill: {bill:.2f} Taka")
    print(f"Demand Charge: {demand_charge} Taka")
    print(f"VAT: {vat:.2f} Taka")
    print(f"Total Bill: {total_bill:.2f} Taka")