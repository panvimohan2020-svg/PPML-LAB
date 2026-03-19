#program to create a dictionary, store values and display values
student = {
        "Name": "Mohan",
        "Age": 222,
        "Course": "Btech",
        "City":"Srikakulam"
}

print("Dictionary Data:")
print(student)

print("\nKeys in Dictionary:")
print(student.keys())

print("\nValues in Dictionary:")
print(student.values())

print("\nKeys-values Pairs:")
for key, value in student.items():
    print(key, ":", value)
