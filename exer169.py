from exer117 import only_words
text_file_name = '1.txt'#input('Please enter the name of text file to be redacted.')
sensitive_words_file = '2.txt'#input('Please enter the name of file which contains sensitive words.')
redacted_file_name = '3.txt'#input('Please enter the name of file in which you want to save redacted information.')
try:
    file = open(text_file_name)
    sensitive_file = open(sensitive_words_file)
    original_text = file.read()
    sensitive_text = sensitive_file.read().lower()
    text = original_text.lower()
    file.close()
    sensitive_file.close()
    print(sensitive_text)
    sensitive_text_list = only_words(sensitive_text)
    print(sensitive_text_list)
    for i in sensitive_text_list:
        if i in text:
            text = text.replace(i,'*'*len(i))
    for k in range(0,len(original_text)):
        if original_text[k] != text[k] and original_text[k].lower() != text[k]:
            original_text = original_text[:k]+'*'+original_text[k+1:]
    redacted_file = open(redacted_file_name,'w')
    redacted_file.write(original_text)
except FileNotFoundError:
    print('Cannot open file.')