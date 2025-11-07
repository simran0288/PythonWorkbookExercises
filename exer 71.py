#The value of π can be approximated by the following infinite series:
#π≈3+4−4+4−4+ 4 −··· 2 × 3 × 4 4 × 5 × 6 6 × 7 × 8 8 × 9 × 10 10 × 11 × 12
#Write a program that displays 15 approximations of π. The first approximation should make
# use of only the first term from the infinite series. Each additional approximation displayed by
# your program should include one more term in the series, making it a better approximation of π
# than any of the approximations displayed previously.
d = 2
e = 3
f=4
total = 3
for number in range(1,16):
    if number==1:
        total = 3
    else:
        q = ((((-1) ** number)* 4) / (d * e * f))
        total = total+q
        d = d+2
        e = e+2
        f = f+2
print(total)

