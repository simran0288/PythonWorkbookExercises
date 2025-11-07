
minutes = float(input('Please enter the number of minuted of air time used in a month: '))
messages = int(input('Please enter the number of text messages used in a month: '))
additional_minutes = 0
additional_messages = 0
if minutes>50:
    additional_minutes = minutes-50
if messages>50:
    additional_messages = messages-50
base_charge = 15
emergency_call_centre = 0.44
additional_minutes_charge = additional_minutes*0.25
additional_messages_charge = additional_messages*0.15
tax = 0.05*(base_charge+emergency_call_centre+additional_minutes_charge+additional_messages_charge)
total = base_charge+emergency_call_centre+additional_minutes_charge+additional_messages_charge+tax
if additional_minutes>0 and additional_messages>0:
    print(f'Base Charge                = ${base_charge:.2f}\n'
          f'Additional minutes charge  = ${additional_minutes_charge:.2f}\n'
          f'Additional messages charge = ${additional_messages_charge}\n'
          f'911 fee                    = ${emergency_call_centre:.2f}\n'
          f'Tax                        = ${tax:.2f}\n'
          f'Total                      = ${total:.2f}')
elif additional_messages>0:
    print(f'Base Charge                = ${base_charge:.2f}\n'
          f'Additional messages charge = ${additional_messages_charge}\n'
          f'911 fee                    = ${emergency_call_centre:.2f}\n'
          f'Tax                        = ${tax:.2f}\n'
          f'Total                      = ${total:.2f}')
if additional_minutes>0:
    print(f'Base Charge                = ${base_charge:.2f}\n'
          f'Additional minutes charge  = ${additional_minutes_charge:.2f}\n'
          f'911 fee                    = ${emergency_call_centre:.2f}\n'
          f'Tax                        = ${tax:.2f}\n'
          f'Total                      = ${total:.2f}')
else:
    print(f'Base Charge                = ${base_charge:.2f}\n'
          f'911 fee                    = ${emergency_call_centre:.2f}\n'
          f'Tax                        = ${tax:.2f}\n'
          f'Total                      = ${total:.2f}')