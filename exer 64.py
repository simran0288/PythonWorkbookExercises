n = [4.95, 9.95, 14.95, 19.95, 24.95]
print(f"{'Original Price':<15} {'Discount Amount':<15} {'New Price':<15}")
print("-"*45)
for i in n:
    discount = 0.60*i
    new_price = i-discount
    print(f'{i:<15.2f}{discount:<15.2f}{new_price:<15.2f}')