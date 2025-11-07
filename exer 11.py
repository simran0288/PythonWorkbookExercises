#read the value from user in american mpg
mpg = float(input("What is your fuel efficiency in american miles per gallon? "))
#1 us mpg = 235.215 L/100Km  convert mpg to L/100Km
print("Fuel efficiecy in L/100Km = ", mpg*235.215)