#Ask user for no. of ft and inches
feet = int(input("Please enter the number of feet: "))
inches = int(input("Please enter the number of inches: "))
h_inch = (feet*12)+inches
h_cm = h_inch*2.54
print("Height in cm = ", h_cm)