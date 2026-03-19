def factorial(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res

a, b = factorial(5), factorial(7)
print(a, b)