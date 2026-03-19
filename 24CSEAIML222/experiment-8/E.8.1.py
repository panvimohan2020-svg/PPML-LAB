def square_of_number():
    number = int(input("Enter a number: "))
    if number % 2 == 0:
        print(f"Square: {number ** 2}")
    else:
        print("Number is odd.")

square_of_number()