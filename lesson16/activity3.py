def factorial(x):
    """HERE COMES THE DOC STRING!!"""
    if x == 0 or x == 1:
        return 1
    else:
       return x * factorial(x - 1)
        
print(factorial(4))