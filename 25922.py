"""def composite_identity(f,g):
    return lambda x: f(g(x)) == g(f(x))

add_one = lambda x: x + 1        
square = lambda x: x**2  
b1 = composite_identity(square, add_one)
print(b1(0))
print(b1(4))
"""
def count(x):
    i , j  = 1 , 0 
    while i <= x :
        sum = x * i
        if five(sum):
            j += 1


        i += 1
    return j 

def five(y):
    m , total = y , 0
    while m >= 1:
        m , k = m // 10 , m % 10
        total += k 
    if total == 5 :
        return True


print(count(10))


