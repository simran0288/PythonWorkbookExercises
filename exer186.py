def run_length_encoding(decompressed_list,compressed_list = []):
    copy = decompressed_list
    if not decompressed_list:
        return []
    compressed_list.append(copy[0])
    compressed_list.append(1)
    number = compressed_list[-1]
    if len(copy) >= 2:
        while copy[0] == copy[1]:
                    copy.pop(0)
                    print(copy)
                    number += 1
                    compressed_list[-1] = number
        else:
                    copy.pop(0)
                    return run_length_encoding(copy, compressed_list)
    else:
        return compressed_list
list = ['a','b']
print(run_length_encoding(list))