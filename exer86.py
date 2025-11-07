base_fare = 4
distance_fare = 0.25

def taxi_fare(distance):
    fare = base_fare + ((distance / 0.14) * distance_fare)
    return fare

def main():
    distance = float(input('Please enter the distance travelled in km. '))
    total_fare = taxi_fare(distance)
    print(f'Total taxi fare is ${total_fare:.2f}')

main()
