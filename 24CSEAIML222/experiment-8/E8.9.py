def si(p, t, r):
    return (p * t * r) / 100


p = float(input("Principal amount: "))
t = float(input("Time: "))
r = float(input("Rate of interest: "))

simple_interest = si(p, t, r)

print("Simple Interest =", simple_interest)