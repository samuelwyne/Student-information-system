name = [""] * 3
age = [0] * 3
course = [""] * 3

for i in range(3):
   name[i] = input("Enter your name: ")

   while True:
    try:
        age[i] = int(input("Enter your age: "))

        if 1 <= age[i] <= 120:
            break
        else:
            print("Age must be between 1 and 120.")

    except ValueError:
        print("Please enter numbers only.")
   course[i] = input("Enter your course name: ")

print("\nStudent Details")
for i in range(3):
    print(f"Student {i+1}: {name[i]}, Age: {age[i]}, Course: {course[i]}")
