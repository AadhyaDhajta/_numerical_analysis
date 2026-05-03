#Regula Falsi

import math

# Take function as input
expr = input("Enter function in x: ")

def f(x):
    return eval(expr)


def regula_falsi(a, b, tol):
    # Check valid interval
    if f(a) * f(b) >= 0:
        print("Invalid interval. Try again.")
        return None

    while True:
        # Regula Falsi formula
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))

        print("a =", a, "b =", b, "c =", c)

        # Stopping condition
        if abs(f(c)) < tol:
            return c

        # Update interval
        elif f(a) * f(c) < 0:
            b = c
        else:
            a = c


# Inputs
a = float(input("Enter left endpoint: "))
b = float(input("Enter right endpoint: "))
tol = float(input("Enter tolerance: "))

# Call function
root = regula_falsi(a, b, tol)

# Output
if root is not None:
    print("Approximate root:", root)