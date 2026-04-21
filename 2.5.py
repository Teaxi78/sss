from math import *
def f(x):
  y = (x**3) + (3 * x ** 2) - (24 * x) + 1
  return y
x1 = 0
x2 = 1
eps = 10**(-6)
d = (x1-x2)/2
n = 0
c = x1
print(f'n = {n}   x1 = {x1}   x2 = {x2}')
while abs(d) > eps:
  x1 = round(x1 - f(x1)/(3*x1**2 + 6*x1 - 24), 6)
  x2 = round((c*f(x2) - x2*f(c))/(f(x2) - f(c)), 6)
  y = (x1+x2)/2
  d = (x1-x2)/2
  n += 1
  print(f'n = {n}   x1 = {x1}   x2 = {x2}')
x = y
print(f'x = {x}  n = {n}')
     