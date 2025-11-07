#read the note from the user
note = input("Please enter the note: ")
if note == "C4":
    frequency = 261.63
    print(frequency)

elif note == "D4":
    frequency = 293.66
    print(frequency)

elif note == "E4":
    frequency = 329.63
    print(frequency)

elif note == "F4":
    frequency = 349.23
    print(frequency)

elif note == "G4":
    frequency = 392.00
    print(frequency)

elif note == "A4":
    frequency = 440.00
    print(frequency)

elif note == "B4":
    frequency = 493.88
    print(frequency)

elif note[0] == "C":
    frequency = 261.63/(2**(4-int(note[1])))
    print(frequency)
else:
    print("Calculating the frequency of the note entered is beyond the scope of this program.")
