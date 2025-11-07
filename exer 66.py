#Write a program that reads prices from the user until a blank line is entered.
#Display the total cost of all the entered items on one line, followed by the amount due
# if the customer pays with cash on a second line. The amount due for a cash payment should be
# rounded to the nearest nickel. One way to compute the cash payment amount is to begin by
# determining how many pennies would be needed to pay the total.
# Then compute the remainder when this number of pennies is divided by 5. Finally, adjust the total
# down if the remainder is less than 2.5. Otherwise, adjust the total up.
price = input(f'Please enter the price of first item: ')
if price == '':
    print('Invalid price entered.')
else:
 pennies_in_nickel = 5.00
 nickel = 0.05
 total = float(price)
 while price != "":
    price = input(f'Please enter the price of next item: ')
    if price!="":
     total = total+float(price)
     print(f'Total amount due to exact dollars is: ${total:.02f}')
     total_cents = total*100
     nickels = total_cents%5
     if nickels<2.5:
         amount_due = (total_cents - nickels)/100

     else:
         amount_due = (total_cents+5-nickels)/100
     print(f'Total amount due rounded to nearest nickel is: ${amount_due:.2f}')