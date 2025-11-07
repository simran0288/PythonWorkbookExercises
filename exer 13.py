#read number of dollars and cents from the user

cents = float(input("Please enter the number of cents: "))
#give denomination
toonies = cents//200
t2 = toonies*200
loonies = (cents-t2)//100
l2 = loonies*100
quarters = (cents-t2-l2)//25
q2 = quarters*25
dimes = (cents-t2-l2-q2)//10
d2 = dimes*10
nickels = (cents-l2-t2-q2-d2)//5
n2 = nickels*5
pennies = (cents-t2-l2-q2-d2-n2)
print("Toonies  = ",toonies,"\nLoonies  = ",loonies,"\nQuarters = ",quarters,"\nDimes    = ",dimes,"\nNickels  = ",nickels,"\nPennies  = ",pennies)