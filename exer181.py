def possible_change(dollar_amount,number_of_coins,index = 0):
    cents = dollar_amount*100
    amounts = [25,10,5,1]
    if cents == 0 and number_of_coins == 0:
        return True
    if cents<0 or number_of_coins<0 or index >= 4:
        return False
    possible = possible_change((cents-amounts[index])/100,number_of_coins-1)
    not_possible = possible_change(dollar_amount,number_of_coins,index+1)
    return possible or not_possible
print(possible_change(1,14))