#ask user to enter a letter
alphabet = input("Please enter any alphabet: ")
if alphabet in 'aeiouAEIOU':
    result = "The entered letter is a vowel"
elif alphabet in 'yY':
    result = "Sometimes y is a vowel, and sometimes y is a consonant"
else:
    result = "The entered letter is a consonant"
print(result)