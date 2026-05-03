#Bisection Method

import math

# Take function input
expr = input("Enter function in x: ")

def f(x):
    return eval(expr)


def bisection(a, b, tol):
    # Check valid interval
    if f(a) * f(b) >= 0:
        print("Invalid interval. Try again.")
        return None

    while (b - a) / 2 > tol:
        c = (a + b) / 2
        print("a =", a, "b =", b, "c =", c)

        if f(c) == 0:
            return c
        elif f(a) * f(c) < 0:
            b = c
        else:
            a = c

    return (a + b) / 2


# Inputs
a = float(input("Enter left endpoint: "))
b = float(input("Enter right endpoint: "))
tol = float(input("Enter tolerance: "))

# Call function
root = bisection(a, b, tol)

# Output
if root is not None:
    print("Approximate root:", root)