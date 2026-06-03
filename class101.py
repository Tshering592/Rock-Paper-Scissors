#ctrl + 


'''
print("First python class in class 101")

#integer
a = 23 
print (a)

#String
name = "Tshering"
print (name)

#Float
a = 33.33
print (a)

#complex
a = 4+5
print (a)


name = 'Tshering Finjo Lama'
age = 21
college = 'Texas'
#print ( name, age)
#print ('My name is', name, 'and My age is', age)
print(f'my name is {name}, and my age is {age}')
c = f'my name is {name}, and my age is {age} and my college name is {college}'
print(c)

a = 'string 1'
b = 'string 2'
c = 'string 3'
d = a + b + c
print (d)

inpt = input ('enter something')
print (inpt)
'''
'''
num1 = int (input('enter number 1'))
num2 = int (input('enter number 2'))
add = num1 + num2
print(add)
'''

'''
name1 = 'some name'
name2 = name1
name3 = 'name1'
print(name1)
print(name2)
print(name3)
'''

'''
#list
lst_1 = [1,2,3,4, "Tshering", [1,2,3,4]]
print(lst_1)
'''

'''
item1 = 'tshering'
item2 = 3.5
item3 = 27

lst_2 = ['item1', 'item2', 'item3']
print(lst_2[0], lst_2[-1])
print(len(lst_2))

lst_2.append(1)
lst_2.append('e')
print(lst_2)
'''

'''
#dictionary
student ={
    'name': 'Tshering',
    'roll' : 4,
    'gpa' : 3.5,
    'section' : 'D',
}

print(student['name'])
print(student['roll'])  
print(student['gpa'])
student['section'] = 'C'
student['college'] = 'texas'
print(student)
print(student['section'])
'''

'''
#dictionary
college ={
    'CollegeName': 'Texas College of Management and IT',
    'CollegeLocation': 'Sifal, Chabahil',
    'Courses': ['BIT', 'BCS', 'BHM', 'BBA']
}

name= college.get("CollegeName")
print(name)

location = college.get("CollegeLocation")
print(location)

courses = college.get("Courses")
print(courses)
print(college['Courses'][3])
'''

'''
#Loop
list = [1,2,3,4,5]

for item in list:
    print(item)

for i in range(5): #stop -1
    print(i)

for i in range(3, 10): #start, stop -1
    print(i)

for i in range(3, 10, 3): #start, stop -1, step size
    print(i)

for i in range(0,10,2):
        print(f"the even number is {i}")

for i in range(1,10,2):
        print(f"the odd number is {i}")

for item in list[0:5:1]:
    print(item)
''' 
