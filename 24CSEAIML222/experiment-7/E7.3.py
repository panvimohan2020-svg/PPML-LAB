def primes_in_range(m, n):
    primes = []
    for num in range(m, n + 1):
        if num > 1:
            for i in range(2, num):
                if num % i == 0:
                    break
            else:
                primes.append(num)
    return primes

print(primes_in_range(10, 100))