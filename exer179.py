def square_root(n,guess=1.0):
    if abs(guess**2 - n) < (10**(-12)):
        return guess
    else:
        return square_root(n, (guess+n/guess)/2)
print(square_root(90))
        
        