#read cost of meal ordered at a restaurant by a user
#compute the tax and tip for the meal
#local tax rate = 5% tip = 18%
#output should have tax, tip and grand total formatted as floating point int in two decimal places
cost = float(input("Enter cost of the meal at the restaurant: "))
tax = 5/100*cost
tip = 18/100*cost
total = cost+tax+tip
print("Tax   = $%.2f"%tax , "\n" "Tip   = $%.2f"%tip ,"\n" "Total = $%.2f"%total, sep='')
