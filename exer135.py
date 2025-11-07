def prime_numbers(limit):
        numbers_list = []
        non_zero_list = []
        for i in range(0,limit+1):
            numbers_list.append(i)
        numbers_list[1] = 0
        p = 2
        index = 0
        while p<limit and p!= 0:
            for j in range(p*2,len(numbers_list),p):
                element = numbers_list[j]
                if element%p == 0:
                    numbers_list[j] = 0
                index += 1
            p += 1
        for k in numbers_list:
            if k !=0:
                non_zero_list.append(k)
        return non_zero_list
def main():
    limit = int(input('Please enter the limit upto which you want prime number: '))
    print(prime_numbers(limit))
main()