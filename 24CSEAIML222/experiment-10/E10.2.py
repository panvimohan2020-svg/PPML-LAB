#write a program to create a four base classes having individual methods addition(), subtraction(), multiplication(), division() respectively. create a derived class for all above (multiple inheritance) having member data: data1, data2. Create an object and then perform operations on the data1 and data2.
class Addition:
    def addition(self, a, b):
        return a + b

class Subtraction:
    def subtraction(self, a, b):
        return a - b

class Multiplication:
    def multiplication(self, a, b):
        return a * b

class Division:
    def division(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b

class Calculator(Addition, Subtraction, Multiplication, Division):
    def __init__(self, data1, data2):
        self.data1 = data1
        self.data2 = data2

obj = Calculator(15, 5)

print("Addition:", obj.addition(obj.data1, obj.data2))
print("Subtraction:", obj.subtraction(obj.data1, obj.data2))
print("Multiplication:", obj.multiplication(obj.data1, obj.data2))
print("Division:", obj.division(obj.data1, obj.data2))
