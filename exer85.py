import math  # Import the math module to use sqrt for square root calculation


# Function to calculate the hypotenuse
def calculate_hypotenuse(a, b):
    # Calculate hypotenuse using the Pythagorean theorem
    return math.sqrt(a ** 2 + b ** 2)


def main():
    # Input: Get lengths of the two shorter sides from the user
    a = float(input("Enter the length of the first shorter side: "))
    b = float(input("Enter the length of the second shorter side: "))

    # Call the function to calculate the hypotenuse
    hypotenuse = calculate_hypotenuse(a, b)

    # Output: Display the length of the hypotenuse
    print(f"The length of the hypotenuse is: {hypotenuse:.2f}")


if __name__ == "__main__":
    main()
