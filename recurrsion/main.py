def factorial(n):
    if n == 0:
        return 1
    return n*factorial(n-1)

print(factorial(5))

def sumOfNumbers(n):
    if n == 1 or n == 0:
        return 0
    else: 
        print(n)
        return n + sumOfNumbers(n-1)
    
print(sumOfNumbers(5))
    
def pow(x,y):
    if y == 1:
        return x
    else:
        if y % 2 == 0:
            return(pow(x, y // 2)*pow(x, y // 2))
        else:
            return(pow(x, y // 3)*pow(x, y // 3))
        
print(pow(5,7))