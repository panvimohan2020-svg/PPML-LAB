#write a program to create a class for emloyee having member data: empid, name, basic pay, ta, da, gross pay and member function: 
# disp(),calc(),use parameterized constructor to input the sample data.calc() to find grosas pay=basicpay+10% of ta+40% of da. disp() 
# to display the information implement destructor to releasin memory once use is over. Input an employee details and print

class Employee:
    def __init__(self, empid, name, basic_pay):
        self.empid = empid
        self.name = name
        self.basic_pay = basic_pay
        self.ta = 0
        self.da = 0
        self.gross_pay = 0

    def calc(self):
        self.ta= 0.1 *self.basic_pay 
        self.da= 0.4 *self.basic_pay 
        self.gross_pay = self.basic_pay + self.ta + self.da

    def disp(self):
        print("\nEmployee Details")
        print("Employee ID:", self.empid)
        print("Name:", self.name)
        print("Basic Pay:", self.basic_pay)
        print("TA:", self.ta)
        print("DA:", self.da)
        print("Gross Pay:", self.gross_pay)

    def __del__(self):
        print("\nMemory released for Employee ID:", self.empid)


empid = int(input("Enter Employee ID: "))
name = input("Enter Employee Name: ")
basic = float(input("Enter Basic Pay: "))
ta = float(input("Enter TA: "))
da = float(input("Enter DA: "))  

emp = Employee(empid, name, basic, ta, da)

emp.calc()
emp.disp()

del emp