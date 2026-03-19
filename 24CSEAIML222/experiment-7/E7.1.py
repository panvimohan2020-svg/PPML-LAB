start, end = input("Enter the start and end value of the list: ").split()
start = int(start)
end = int(end)

# Ensure start is less than or equal to end
if start > end:
    start, end = end, start

natural_numbers = list(range(start, end + 1))

total = sum(natural_numbers)
average = total / len(natural_numbers)
largest = max(natural_numbers)
smallest = min(natural_numbers)

print("Natural Numbers:", natural_numbers)
print("Sum:", total)
print("Average:", average)
print("Largest:", largest)
print("Smallest:", smallest)
