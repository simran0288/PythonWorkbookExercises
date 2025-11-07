small_bottles = int(input('Please enter the number of drink containers holding one liter or less: '))
large_bottles = int(input('Please enter the number of drink containers holding more than 1 liter: '))
small_bottles_refund = small_bottles*0.10
large_bottles_refund = large_bottles*0.25
total_refund = small_bottles_refund+large_bottles_refund
print(f'The total refund is ${total_refund:.2f}')