#wap to create a class product having member data: product name, productid, price, quatity,total amount. include member function calculate total() to calculate total amount= price*quantity display to display the product details use parameterized constructor to input product details.

class Product:
    def __init__(self, name, product_id, price, quantity):
        self.product_name = name
        self.product_id = product_id
        self.price = price
        self.quantity = quantity
        self.total_amount = 0

    def calculate_total(self):
        self.total_amount = self.price * self.quantity

    def display(self):
        print("Product Name:", self.product_name)
        print("Product ID:", self.product_id)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print("Total Amount:", self.total_amount)


p1 = Product("Laptop", 101, 50000, 2)
p1.calculate_total()
p1.display()