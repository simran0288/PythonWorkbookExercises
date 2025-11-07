name = input("Please enter a note: ")
note = name[0]
octave = int(name[1])
C = 261.63
D = 293.66
E = 329.63
F = 349.23
G = 392.00
A= 440.00
B= 493.88
if note in ["C","D","E","F","G","A","B"]:
 if note == "C":
    freq = C
 elif note == "D":
    freq = D
 elif note == "E":
    freq = E
 elif note == "F":
    freq = F
 elif note == "G":
    freq = G
 elif note == "A":
    freq = A
 elif note == "B":
    freq = B
 freq = freq/(2**(4-int(name[1])))
else:
    freq = "Not defined"
print(freq)



