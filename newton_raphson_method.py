#Newton–Raphson Method

import math

# Input function and derivative
expr = input("Enter function in x: ")
d_expr = input("Enter derivative of function: ")

def f(x):
    return eval(expr)

def df(x):
    return eval(d_expr)


def newton_raphson(x0, tol):
    while True:
        if df(x0) == 0:
            print("Derivative is zero. Method fails.")
            return None

        x1 = x0 - f(x0) / df(x0)
        print("x =", x1)

        if abs(x1 - x0) < tol:
            return x1

        x0 = x1


# Inputs
x0 = float(input("Enter initial guess: "))
tol = float(input("Enter tolerance: "))

# Call function
root = newton_raphson(x0, tol)

# Output
if root is not None:
    print("Approximate root:", root)