print('     ', end='') # Initial spacing for the header
for column in range(1, 11):
    print(f'{column:5}', end='') # Print the column headers
print() # Move to the next line
for row in range(1, 11):
    print(f'{row:5}', end='') # Print the row header
    for column in range(1, 11):
        print(f'{row * column:5}', end='') # Print the product
    print() # Move to the next line