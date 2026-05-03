#Newton’s Backward Interpolation

n = int(input("Enter number of data points: "))

x = list(map(float, input("Enter x values: ").split()))
y = list(map(float, input("Enter y values: ").split()))

# Difference table
diff = [y.copy()]

for i in range(1, n):
    temp = []
    for j in range(n - i):
        temp.append(diff[i-1][j+1] - diff[i-1][j])
    diff.append(temp)

xp = float(input("Enter value of x: "))

h = x[1] - x[0]
u = (xp - x[-1]) / h

result = y[-1]
fact = 1
u_term = 1

for i in range(1, n):
    u_term *= (u + (i-1))
    fact *= i
    result += (u_term * diff[i][-1]) / fact

print("Interpolated value:", result)