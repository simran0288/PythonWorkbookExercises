#read 3 int from user
i1 = int(input("Please enter interger 1:"))
i2 = int(input("Please enter interger 2:"))
i3 = int(input("Please enter interger 3:"))
maxi = max(i1,i2,i3)
mini = min(i1,i2,i3)
middle = i1+i2+i3-maxi-mini
print(mini,middle,maxi)