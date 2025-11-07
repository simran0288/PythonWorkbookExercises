def reverse_lookup(dictionary,value):
    key_list = []
    for key in dictionary:
        if dictionary[key] == value:
            key_list.append(key)
    return key_list
def main():
    dictionary = {'antar':'dawson','harsimran':'dawson','jassi':'dawson','simran':'chelsea','arsh':'chelsea','ashav':'chelsea','tarun':'chelsea','navu':'chelsea'}
    value = 'skyview'
    print(reverse_lookup(dictionary,value))
if __name__ == '__main__':
    main()