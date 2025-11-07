
#read input from user for human years
humanYears = float(input("Please enter the number of human years: "))
if humanYears in [0,2]:
    result = float(10.5*humanYears)
elif humanYears > 2:
    result = float((2*10.5)+((humanYears-2)*4))
else:
    result = "Please enter a valid number"
print(result)