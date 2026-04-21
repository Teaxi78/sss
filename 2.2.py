from math import· 
def f(x): 
    num = 2**x-2 2'cos(x) 
    return num 
eps = 1 
a = 0.5 
b = 1 
while eps > 0.001: 
    C = (a+b)/2 
    if f(a)*f(C) < O: 
    b = C 
else: 
    a = C
    eps (b - a)/2 
Answer = (a + b)/2 
print (Answer)