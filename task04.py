# Task 1: Unique Number Analyzer (Set)
# Get 10 numbers from the user and store them in a set.
from unittest import result

numbers=set()
print("Enter the 10 numbers: ")
for i in range(1,11):
    num=input()
    numbers.add(num)

# Display all unique numbers.
print(numbers)

# Add a new number using add().
numbers.add(26)
print(numbers)

# Remove a particular number using remove() or discard().
numbers.remove(26)
print(numbers)

numbers.discard(82)
print(numbers)

# Check whether a given number exists in the set using the in operator.
if 5 in numbers:
    print("5 is in the set")
else:
    print("5 is not in the set")

# Create another set containing 5 numbers.
setnumber={10,20,50,30,40,50}
print(setnumber)

# Find the union of both sets.
union=setnumber.union(numbers)
print(union)

# Find the intersection of both sets.
inter=setnumber.intersection(numbers)
print(inter)

# Find the difference between the two sets.
diff=setnumber.difference(numbers)
print(diff)

# Display the total number of unique elements using len().
print(len(numbers))

# Task 2: Employee Details Management (Dictionary)
# Create a dictionary with employee ID, name, age, department, and salary.
employee={
    "name":"Hari",
    "age":28,
    "dept":"IT",
    "salary":25000
}
# Display all employee details.
print(employee)

# Access and display the employee's name and salary using keys.
print(employee["name"])
print(employee["salary"])

# Add a new key called experience with a value.
employee["experience"]="Fresher"
print(employee)

# Update the employee's salary.
employee["salary"]=28000
print(employee["salary"])

# Remove the age key using pop().
print(employee.pop("age"))
print(employee)

# Display all keys using keys().
print(employee.keys())

# Display all values using values().
print(employee.values())

# Display both keys and values using items() and a loop.
for key,values in employee.items():
    print(key,":",values)

# Check whether the key department exists in the dictionary using a conditional statement.
if "department" in employee:
    print("Department key exists")
else:
    print("Department key does not exist")