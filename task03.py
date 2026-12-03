# Task 1: Student Marks Management (List)


# Get marks of 5 students from the user and store them in a list.
stud_mark=[]
for i in range(5):
    a=int(input(f'Enter Student{i+1} Mark :'))
    stud_mark.append(a)

# Display all the marks.
print(stud_mark)

# Add a new student's mark using append().
stud_mark.append(86)
print(stud_mark)

# Insert a mark at the second position using insert().
stud_mark.insert(1,90)
print(stud_mark)

# Remove a particular mark using remove().
stud_mark.remove(86)
print(stud_mark)

# Display the highest and lowest marks using max() and min().
print(max(stud_mark))
print(min(stud_mark))

# Calculate the total and average marks.
print(sum(stud_mark))
print(sum(stud_mark)/len(stud_mark))

# Sort the marks in ascending order.
print(sorted(stud_mark))

#count how many students scored above 75 marks using loop
count=0
for i in stud_mark:
    if i>75:
        count +=1

print("the no of students scored above 75 marks :",count)

#Display only the marks greater than or equal to 50 using a loop and conditional statement.
for i in stud_mark:
    if i>=50:
        print("the marks above 50 :",i)



# Tuple operations

# Create tuple
animals = ("dog", "cat", "lion", "elephant")

# Display tuple animals
print(animals)

# Display the first and last animals using indexing
print("First animal :", animals[0])
print("Last animal :", animals[-1])

# Display the first 3 animals using slicing
print("First 3 animals :", animals[:3])

# Check whether a particular animal is available using the in operator
search_animal = "tiger"

if search_animal in animals:
    print("Found animal :", search_animal)
else:
    print("Not found :", search_animal)

# Count how many times a particular animal appears using count()
print("Dog count :", animals.count("dog"))

# Find the position of an animal using index()
print("Cat position :", animals.index("cat"))

# Concatenate another tuple containing 2 new animals
new_animals = ("tiger", "horse")
print(new_animals)

all_animals = animals + new_animals
print("All animals :", all_animals)

# Repeat the tuple twice using the * operator
repeat = all_animals * 2
print("Repeated 2 times :", repeat)

# Iterate through the tuple and display each animal separately
print("\nDisplay each animal in tuple")

for i in all_animals:
    print(i)