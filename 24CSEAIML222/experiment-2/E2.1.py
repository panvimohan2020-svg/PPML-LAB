#Program to calculate simple interest and compound interest

#Taking input from the user 
p = float(input("Enter the Principal Amount: "))
r = float(input("Enter the Rate of Interest (%): "))
t = float(input("Enter Time in (years): "))
n = int(input("Enter number of times interest is compounded per year: "))
t = float(input("Enter time in years: "))

#Simple Interest Formula: (P * R * T)/100

simple_interest = (p * r * t)/100

print("The Simple Interest is = ", simple_interest)


# Compound Interest Formula:
# CI P * (1 + r/n)**(n*t)

CI =p*(1+r/n)**(n*t)

print("the compound interest = ", CI)

