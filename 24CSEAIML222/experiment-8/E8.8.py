def largest(a,b,c):
    if a>b and a>c:
        return "a is largest"
    elif b>a and b>c:
        return "c is the largest"
    else:
        return"c is the largest"
    a=int(input("Enter a"))
    b=int(input("Enter b"))
    c=int(input("Enter c"))
    print("Largest value is:",largst(a,b,c))