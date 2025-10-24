#json A
import json

# Step 1: Create a dictionary with student details
students = [
    {"name": "Ali", "age": 20, "marks": 85},

    {"name": "Sara", "age": 19, "marks": 65},
    {"name": "Ahmed", "age": 22, "marks": 75},
    {"name": "Fatima", "age": 21, "marks": 90}
]

# Step 2: Write data to JSON file
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

# Step 3: Read data back from file
with open("students.json", "r") as file:
    data = json.load(file)

# Step 4: Print only students with marks > 70
print("Students with marks > 70:")
for student in data:
    if student["marks"] > 70:
        print(student)

# Step 5: Convert JSON file content to JSON string and print
json_string = json.dumps(data, indent=4)
print("\nJSON String Format:\n", json_string)



# json B
import csv

# Step 1: Create a CSV file with product data
with open("products.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["id", "name", "price", "quantity"])
    writer.writerow([1, "Laptop", 1200, 5])
    writer.writerow([2, "Keyboard", 300, 10])
    writer.writerow([3, "Mouse", 250, 15])
    writer.writerow([4, "Monitor", 800, 7])

# Step 2: Read CSV and calculate total value
total_value = 0
print("Products with price > 500:")

with open("products.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        price = float(row["price"])
        quantity = int(row["quantity"])
        total_value += price * quantity
        if price > 500:
            print(row)

print("\nTotal value of all products:", total_value)

# Step 3: Append a new product to same file
with open("products.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([5, "Printer", 600, 4])

print("\n New product appended successfully!")




# json C
import csv
import json

# Step 1: Assume users.csv already exists with name, email, age
# Example data creation (you can skip if file already exists)
with open("users.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "email", "age"])
    writer.writerow(["Asad", "asad@gmail.com", 21])
    writer.writerow(["Hina", "hina@yahoo.com", 17])
    writer.writerow(["Zain", "zain@hotmail.com", 23])

# Step 2: Read CSV and filter users age > 18
filtered_users = []
with open("users.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if int(row["age"]) > 18:
            filtered_users.append(row)

# Step 3: Save selected users to users.json
with open("users.json", "w") as json_file:
    json.dump(filtered_users, json_file, indent=4)

print("\n users.json created successfully with users aged above 18.")
