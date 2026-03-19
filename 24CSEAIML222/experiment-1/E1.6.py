#Write a program to input your mark for three subjects and calculate sum and average.

java = float(input("enter mark of java"))
python = float(input("enter mark of python"))
c = float(input("input mark of c"))

sum = java+python+c
average = sum/3

print("sum is",sum)
print("average is",average)