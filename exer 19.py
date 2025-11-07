height = float(input('Please enter the height from which the object is dropped in meters: '))
initial_velocity  = 0
acceleration = 9.8
final_velocity = ((initial_velocity**2)+(2*acceleration*height))**(1/2)
print(f'The object was travelling at a velocity of {final_velocity} meters per second when it hit the ground.')