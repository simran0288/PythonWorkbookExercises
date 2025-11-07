from random import randint
def random_license_plate():
    license_plate = ''
    length = randint(6,7)
    if length == 6:
      for i in range(0,3):
          number = randint(65,90)
          letter = chr(number)
          license_plate = license_plate+letter
      for i in range(0,3):
          number = randint(0,9)
          number = str(number)
          license_plate = license_plate+number
    if length == 7:
      for i in range(0,4):
          number = randint(0,9)
          number = str(number)
          license_plate = license_plate+number
      for i in range(0,3):
          number = randint(65, 90)
          letter = chr(number)
          license_plate = license_plate + letter
    return license_plate
def main():
    output = random_license_plate()
    print(f'The random license plate number is {output}.')
main()