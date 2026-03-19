a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))

D = b*b - 4*a*c

if D > 0:
    print("Two real roots:", (-b + D**0.5)/(2*a), (-b - D**0.5)/(2*a))
elif D == 0:
    print("One real root:", -b/(2*a))
else:
    print("No real roots")

