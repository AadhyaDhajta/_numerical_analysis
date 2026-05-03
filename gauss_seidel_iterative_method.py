#Gauss–Seidel Method

# Number of variables
n = int(input("Enter number of variables: "))

# Coefficient matrix
a = []
print("Enter coefficient matrix:")
for i in range(n):
    row = list(map(float, input().split()))
    a.append(row)

# Constants
b = list(map(float, input("Enter constants: ").split()))

# Initial guess
x = [0 for _ in range(n)]

tol = float(input("Enter tolerance: "))

while True:
    x_old = x.copy()

    for i in range(n):
        s = b[i]

        for j in range(n):
            if i != j:
                s -= a[i][j] * x[j]   # uses updated x immediately

        x[i] = s / a[i][i]

    print("New values:", x)

    # Check convergence
    if max(abs(x[i] - x_old[i]) for i in range(n)) < tol:
        break

# Output
print("\nSolution:")
for i in range(n):
    print("x", i+1, "=", x[i])
    