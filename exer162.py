from exer117 import only_words
filename = '2.txt'
try:
        file = open(filename)
        text = file.read()
        text = text.lower()
        file.close()
        diction = {'a':0,'b':0,'c':0,'d':0,'e':0,'f':0,'g':0,'h':0,'i':0,'j':0,'k':0,'l':0,'m':0,'n':0,'o':0,'p':0,'q':0,'r':0,'s':0,'t':0,'u':0,'v':0,'w':0,'x':0,'y':0,'z':0}
        alphabets = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        words_list = only_words(text)
        for i in words_list:
           for k in alphabets:
                count = i.count(k)
                if count>0:
                        diction[k] += 1
        minimum = min(diction.values())
        least_used_letters_list = []
        for j in diction:
                if diction[j] == minimum:
                        least_used_letters_list.append(j)
        print(f'From total of {len(words_list)} words provided, the letter(s) which were used least are: {least_used_letters_list}.')
        for l in diction:
            print(f'The proportion of words that used letter {l} is {(diction[l]/len(words_list)*100):05.2f}%')
except FileNotFoundError:
        print('Cannot open file.')