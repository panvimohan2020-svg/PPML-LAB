# Input different types of values
num_int = int(input("Enter an Integer value: "))
num_float = float(input("Enter a float value: "))
text = input("Enter a string: ")
num_bool_input = input("Enter a boolean value (True/False): ")
num_complex = complex(input("Enter a complex value (e.g., 5+3j): "))

# Convert string input to actual boolean
if num_bool_input == "True":
    num_bool = True
else:
    num_bool = False

# Display string operations
print("\n--- String Results ---")
print("Upper Case             :", text.upper())
print("Lower Case             :", text.lower())
print("First Letter Capitalized:", text.capitalize())
print("Length of String       :", len(text))
