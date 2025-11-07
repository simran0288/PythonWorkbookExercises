#read an int from user
number = int(input("Please enter an integer: "))
if number%2 == 0:
    result = "Integer is even"
else:
    result = "Integer is odd"
print(result)