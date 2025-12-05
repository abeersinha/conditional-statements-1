actual_cost = float(input("Please enter the actual cost: "))
sale_amount = float(input("Please enter the sale amount: "))
if sale_amount > actual_cost:
    print("Profit")
elif sale_amount < actual_cost:
    print("Loss")
else:
    print("No Profit No Loss")
    