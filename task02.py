# String Task

fname=input('Enter first name: ')
lname=input('Enter last name: ')

# Combine both names
print(fname+lname)
print(fname+' '+lname)

# full name using string formatting
fullname=fname+lname
print('fullname: {}'.format(fullname))


#Fullname in uppercase and lowercase
print(fullname.upper())
print(fullname.lower())

# character length
print(len(fullname))

# print character using loop
for i in fullname:
    print(i)

# skip spaces using continue
for i in fullname:
    if(i==' '):
        continue
    else:
        print(i)

# fullname starts with specific letter
if fullname.startswith('H'):
    print('Name starts with H')
else:
    print('Name not starts with H')

# first 3 characters and last 3 characters using slicing
print(fullname[:3])
print(fullname[-3:])