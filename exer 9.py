#read the amount of money deposited in the account by the user
money = float(input("Enter the money deposited in savings account: "))
#compute and display money in savings acc after 1,2 and 3 years with 4% interest rate per year
money1 = 4/100*money + money
money2 = 4/100*money1 + money1
money3 = 0.04*money2 + money2
print("Money after 1 year = ", "%.2f"%money1,"\n""Money after 2 years = ", "%.2f"%money2,"\n""Money after 3 years = ", "%.2f"%money3)
#formula for compound interest = A = P(1+(r/n))^nt
#where A = total amount with interest, P = principal amount, r = interest rate,
#n = number of times the interest is compounded per year, t = time in years
#using this formula
A = money*((1+0.04)**3)
print(A)
