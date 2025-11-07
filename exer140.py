def postal_codes(postal_code):
     diction = {'A':'Newfoundland','B':'Nova Scotia','C':'Prince Edward Island','E':'New Brunswick' ,'G':'Quebec','H':'Quebec','J':'Quebec','K':'Ontario',
                'L':'Ontario','M':'Ontario','N':'Ontario','P':'Ontario','R':'Manitoba','S': 'Saskatchewan' ,'T':'Alberta','V':'British Columbia',
                'X':'Nunavut or Northwest Territories','Y':'Yukon'}
     if postal_code[1] == '0':
         area = 'rural'
     elif postal_code[1] == '1':
         area = 'urban'
     else:
         print('Please enter valid postal code')
     if postal_code[0] not in diction:
         print('Please enter valid postal code')
     province = diction[postal_code[0]]
     return province+'\'s '+area
postal_code = input('Please enter your postal code: ')
print(f'The postal code is for an address in {postal_codes(postal_code)} area.')