x = float(input('Please enter a number for which you want to find square root: '))

# Initial guess for square root
guess = x / 2

# Calculate the initial difference
difference = guess * guess - x

# If the difference is negative, take the absolute value
if difference < 0:
    difference = -1 * difference

# Iteratively improve the guess until the difference is sufficiently small
while difference > 10 ** -12:
    # Update the guess using the Babylonian method
    new_guess = (guess + (x / guess)) / 2
    guess = new_guess

    # Calculate the new difference
    difference = guess * guess - x

    # If the difference is negative, take the absolute value
    if difference < 0:
        difference = -difference

# Output the approximate square root
print(f'The approximate square root of {x} is {guess}')
