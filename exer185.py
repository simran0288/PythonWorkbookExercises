def run_length_decoding(compressed_list, decompressed_list=[]):
    length = len(compressed_list)
    if length == 2:
        number = compressed_list[-1]
        if number == 1:
            decompressed_list.append(compressed_list[0])
            return decompressed_list
        else:
            decompressed_list.append(compressed_list[0])
            compressed_list[-1] = number-1
            return run_length_decoding(compressed_list, decompressed_list)  
    if len(compressed_list) > 2:
        result1 = run_length_decoding(compressed_list[:2])
        decompressed_list+result1
        return run_length_decoding(compressed_list[2:], decompressed_list)        
        
def main():
    compressed_list = ['a',6,'b',4,'c',1]
    print("Compressed list = ",compressed_list)
    output = run_length_decoding(compressed_list)
    print("Decompressed_list = ",output)
main()