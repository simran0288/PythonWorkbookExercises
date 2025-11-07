#read the number of seconds from user
sec = int(input("Please enter the number of seconds: "))
d = sec//86400
d1 = d*86400
hh = (sec-d1)//3600
h1 = hh*3600
mm = (sec-d1-h1)//60
m1 = mm*60
ss = (sec-d1-h1-m1)
print(d,":%02d"%hh,":","%02d"%mm,":%02d"%ss, sep="")