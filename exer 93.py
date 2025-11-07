w = 80
def center(s,w):
    if len(s) >= w:
        return s
    elif len(s)<w:
        spaces = (w - len(s))//2
        string = (" "*spaces)+s
        return string
def main():
  print(center('I love myself.',w))
  print(center('How are you?',w))
main()