frequency = float(input('Please enter the frequency of the note: '))
note = ''
if 260.63<=frequency<=262.63:
    note = 'C4'
elif 292.66<=frequency<=294.66:
    note = 'D4'
elif 328.63<=frequency<=330.63:
    note = 'E4'
elif 348.23<=frequency<=350.23:
    note = 'F4'
elif 391<=frequency<=393:
    note = 'G4'
elif 439<=frequency<=441:
    note = 'A4'
elif 492.88<=frequency<=494.88:
    note = 'B4'
else:
    print('The frequency does not correspond to a known note.')
if note != '':
    print(f'The frequency {frequency} corresponds to note {note}.')