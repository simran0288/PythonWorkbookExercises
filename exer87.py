first_item_rate = 10.95
subsequent_item_rate = 2.95

def shipping_calculator(no_of_items):
    total_shipping = first_item_rate + ((no_of_items - 1) * subsequent_item_rate)
    return total_shipping

def main():
    no_of_items = int(input('Please enter the total number of items to be shipped: '))
    total = shipping_calculator(no_of_items)
    print(f'The total shipping cost for {no_of_items} is ${total}.')

main()
