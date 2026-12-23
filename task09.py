# Exception handling

try:
    students=['Hari','levon','prithiv','vasan','Arun']
    index=int(input("enter index:"))
    print(students[index])
except IndexError:
    raise print("Invalid index")

# File Handling
stud_name=input("enter student name:")
stud_age= input("enter student age:")
stud_course=input("enter student course:")
file=open("student.txt","w")
file.write(stud_name)
file.write(stud_age)
file.write(stud_course)
file=open("student.txt","r")
result=file.readline()
print(result)



file=open("notes.txt","w")
file.write( "fqegflbf\n")
file.write( "berdv4ew\n")
file.write( "wgwgwgr4\n")
file.write( "gwrgwggr\n")
file.write( "jgslkhjgr\n")

file=open("notes.txt","r")
sentence=file.readlines()
for line in sentence:
    print(line)

print("count: ",len(sentence))



