lp = input("Please enter license plate number: ")
length  = len(lp)
if length == 6:
    if ("A" <= lp[0] <= "Z") and ("A" <= lp[1] <= "Z") and \
            ("A" <= lp[2] <= "Z") and ("0"<=lp[3]<="9") and \
            ("0"<=lp[4]<="9") and ("0"<=lp[5]<="9"):
        print("Characters are valid for an older style license plate")
    else:
        print("Invalid license plate")
elif length == 7:
    if ("A" <= lp[4] <= "Z") and ("A" <= lp[5] <= "Z") \
            and ("A" <= lp[6] <= "Z") and ("0"<=lp[0]<="9") \
            and ("0"<=lp[1]<="9") and ("0"<=lp[2]<="9") and \
            ("0"<=lp[3]<="9"):
        print("Characters are valid for a newer style license plate")
    else:
        print("Invalid license plate")
else:
    print("Invalid license plate")

