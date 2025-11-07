pressure = float(input('Please enter the pressure in kilopascals: '))
pressure_pounds_per_square_inch = pressure*0.145038
pressure_millimeters_of_mercury = pressure*7.50062
pressure_atmospheres  = pressure*0.00986923
print(f'Pressure in pounds per square inch = {pressure_pounds_per_square_inch} psi\n'
      f'Pressure in millimeters of mercury = {pressure_millimeters_of_mercury} mmHg\n'
      f'Pressure in atmospheres = {pressure_atmospheres} atm')