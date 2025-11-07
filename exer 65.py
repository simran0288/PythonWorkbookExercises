#Write a program that displays a temperature conversion table for degrees Celsius and
# degrees Fahrenheit. The table should include rows for all temperatures between 0 and 100 degrees
# Celsius that are multiples of 10 degrees Celsius. Include appropriate headings on your columns.
print(f"{'Temperature in degrees Celsius':<35}{'Temperature in degrees Fahrenheit':<35}")
for tempC in range(0,101,10):
     f = (tempC*(9/5))+32
     print(f'{tempC:<35.2f}{f:<35.2f}')