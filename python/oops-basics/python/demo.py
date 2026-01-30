# print("hello world")
# print(5)
# print(4*5)
# print("i am karan\ni am learning python")

# # print("Hey i am a "good boy" and trying to learn python ")
# # error since python is understading it as first quote finish before good and second starts
# # after boy then what is good boy for resolving this \"___\" is used
# print("hey i am a \"good boy\" and learning python")

# print("hey",6,7,sep='->',end="->NULL")
# output : hey->6->7->NULL
# # a = 7283
# # b = True
# # c = "Harry"
# d = None
# e =complex(2,4)
# # print(e)
# # print(b)
# # print("the type of a is" ,type(a))
# # print("the type of a is" ,type(b))
# # print("the type of a is" ,type(c))
# # print("the type of a is" ,type(d))
# # print("the type of a is" ,type(e))
# # list = [1,2.3,"apple","alon"]

# list in python is like vector in c++ but list can store elements of different datatypes and
# memory allocation is random in python 
# # tuple = [2,3,["parrot","lion"] , "tiger"]
# # print(list)
# # print(tuple)
# # # map:dictionary like a set of key value pairs
# # dict= {"name":"karan" , "roll no.": "0101cs"}
# # print(dict)


# # ### EVERYTHING IN PYTHON IS OBJECT  
# print(5//2)

# # Question: make a calculator.
# # a = input("Enter first operand")
# # b = input("Enter second operand")
# # print("The value of", a, "+", b,"is",a + b)
# # print("The value of", a, "-", b,"is",a - b)
# # print("The value of", a, "*", b,"is",a * b)
# # print("The value of", a, "/", b,"is",a / b)

# # Lecture 3
# # # a = 1
# # # b = 2
# # # print(a+b)    #o/p :3
# # a = "1"
# # b = "2"
# # print(a+b)  #o/p: 12

# # TYPECASTING : 1. Explicit(done by programer)  2. Implicit(done by python itself)
# # a = "1"
# # b = "2"
# # print(int(a) + int(b)) 
# alpha = 'a'
# beta = 'b'
# print(int(alpha) + int(beta))   # wrong code 
# print(ord(alpha) + ord(beta))   # correct code ord() function to get the
# ASCII value of each character.

# # # IMPLICIT
# c = 1.3
# d = 4
# print(c+d)

# # BY DAVE GRAY

# # line1 = "********************"
# # line2 = "*                  *"
# # line3 = "*      WELCOME!    *"
# # line2 = "*                  *"
# # line1 = "********************"

# # print('') # I NEED A BLANK LINE 
# # print(line1)
# # print(line2)
# # print(line3)
# # print(line2)
# # print(line1)


# # # IF ELSE STATEMENT
# x = 43
# if x>10:
#     print("yes")
# else:
#     print("no")

# # TERNARY OPERATOR

# print('yes') if x>10 else print('no')

# # ## LECTURE 4 OF DAVE GRAY (Data types)

# # 1) string data type
# # literal assignment
# first = 'Dave'
# second = 'Gray'

# # print(type(first))
# # print(type(first) == str)
# print(isinstance(first , str))

# # CONSTRUCTOR FUNCTION (like str())
# pizza = str("peperoni")
# pizza = "peperoni"
# print(type(pizza))
# print(type(pizza) == str)
# print(isinstance(pizza,str))

# # concatination of string
# fullname = first + " " +second
# print(fullname)

# # # typecasting in str
# decade = str(1980)
# print(type(decade))
# no = int(decade) + 10
# print(no)

# # # Multiplt lines
# multiline = '''
# Hey, how are you ?

#                          I was just checking in!

#                          ALl good.

# '''
# # print(multiline)

# # Escaping special characters
# # sentence = 'I\'m back at work!\t Hey!\n\n Where\'s this at located'
# # print(sentence)

# # string methods
# # print(first)
# # print(first.lower()) # for making all letters in lower format
# # print(first.upper()) # for making all letters in upper format

# print(multiline.title()) # for making every word in proper form,i.e,1st letter in capital and other letter in small case
# print(multiline.replace("good" , "ok"))
# print(multiline)
# print(len(multiline)) # for finding length of string
# print(len(multiline))


# # BRO CODE PYTHON 12:00:00

# *Variable: a container for a value behaves as value that it contains.
# # four basic datatypes: 1.Strings 2.Integer 3.Float 4.Bool
# a = 12*60
# print(a)
# age = 21  #integer
# age += 1
# print(" I a\'m "+ str(age))  # typecasting of string

# height = 250.5 # float
# print("my height is " + str(height))

# Lecture :2 
# Multiple assignment = It allows us to assign multiple variables at the same time in one line of code
# name = "karan"
# age = 21
# student = True

# name, age , student = "karan" , 21, True    #Multiple assignment
# print(name) 
# print(age) 
# print(student) 

# mango =10
# apple =10
# banana =10
# orange =10
# mango = apple = banana = orange = 10
# print(mango)
# print(apple)
# print(banana)
# print(orange)

# Lesson 3 Methods in string
# name = "bro What Are YOU DOING"
# print(len(name))
# print(name.find("B")) # to find position of any letter
# print(name.capitalize()) # to write all the letters in formal way like 1st letter capital and further letters small
# print(name.upper()) # to make all letters in capital
# print(name.lower()) # to make all letters in small
# print(name.replace("o","a"))
# print(name.isdigit())
# print(name.isalpha()) # to see that if there are any spaces in the name string or not
# print(name.count("o")) # to find count of a particular no. 
# str_x = "Emma is good developer. Emma is a writer"
# print(str_x.count("Emma"))
# print(name*3) 

# LESSON 4 TYPECASTING
# x = 1  # int
# y = 2.0  #float
# z = "3" #string


# # print(x)
# print(z*3)
# print(int(y))
# print(int(z)*3)

# print(str(x))
# print(str(y))

# LESSON 5 INPUT
# when we accept user input it is always of the string datatype
#  whether you take an integer as an input
# name = input("what is yout name?: ")
# age = input("How old are you? : ")
# age = age + 1 # error since only string can be concetinated with string sice 1 is an integer 
#               # and age you took as input that''s why it is a string  
# age = int(age) +1# or age =int(input("How old are you? : "))

# print("Hello " +name)
# print("You are " + str(age) + " years old")
# print(age)


# str1,str2,str3 = input("Enter three strings").split(" ")
# print()
# print("Name1:",str1)
# print("Name2:",str2)
# print("Name3:",str3)


# Lesson :06 Math Operations
# import math
# pi = -3.14
# a = 5
# b = 3
# c = 10
# print(round(pi))
# print(math.ceil(pi))
# print(math.floor(pi))
# print(abs(pi))   # for absolute value
# print(pow(pi,2))
# print(math.sqrt(36))
# print(max(a,b,c))
# print(min(a,c,b))

# Lesson:07 Slicing 
# Slicing : Create a substring by extracting element from another string indexing[] or slice()
#           [start:stop:step]  starting index is inclusive and stopping index is exclusive
#           first index is 0 and step is an optional field and it is how you are increasing 
#           your index between starting and ending
# name = "karan gupta"
# print(name[0:5]) # or name[ :5] same work
# funky_name = name[0:12:2] # or [ : : 2] same work
# print(funky_name)

# reversed_name = name[: :-1]
# print(reversed_name)

# slice() is used to slice object
# website1 = "http://google.com"
# website2 = "http://wikipedia.com"

# slice = slice(7,-4) # slicing stats from index 7 and ends at index -4
# print(website1[slice])
# print(website2[slice])
# Certainly! In Python, you can use the `slice()` function to create and manipulate slices of sequences such as lists, strings, or tuples. Let me explain how it works:

# 1. **Syntax**:
#    The `slice()` function takes three optional parameters: `start`, `end`, and `step`. It returns a slice object that represents a section of the sequence.
#    slice(start, end, step)

#    - `start`: An integer specifying the position to start the slicing (default is 0).
#    - `end`: An integer specifying the position to end the slicing.
#    - `step`: An integer specifying the step of the slicing (default is 1).

# 2. **Example 1**:
#    Let's create a tuple and use a slice object to get only the first two items:

#    a = ("a", "b", "c", "d", "e", "f", "g", "h")
#    x = slice(2)
#    print(a[x])  # Output: ('a', 'b')
#    The slice x includes elements from index 0 up to (but not including) index 2. So, it returns the first two elements of the tuple: ('a', 'b').

# 3. **Example 2**:
#    We can also specify the start and end positions explicitly:
#    x = slice(3, 5)
#    print(a[x])  # Output: ('d', 'e')

# 4. **Example 3**:
#    To return every third item, use the `step` parameter:
#    x = slice(0, 8, 3)
#    print(a[x])  # Output: ('a', 'd', 'g')

# Remember that the `slice()` function allows you to extract specific portions of a sequence
# without modifying the original 

# Lesson: 08 conditional statement
# Ques 1:
# age = int(input("Enter your age: "))

# if age<18 and age>0:
#     print("you are a child")
# elif (age >= 18 )and (age<35):
#     print("you are an adult")
# else :
#     print("you have not been born yet")

# Ques 2: and ,or
# temp = int(input("what is temperature outside? : "))
# if temp>=0 and temp <= 30:
#     print("temp is good outside")
# elif temp < 0 or temp >30:
#     print("temp is bad today")

# Ques 03: while
# name = input()
# while len(name) != 0:
#     print("hello "+name)
#     break                   # otherwise it w'll be an infinite loop

# Ques 04: for loop , while => infinite loop
#                     for   => limited time

# for i in range(10):
#     print(i +1 , end=" ")

# for j in range(50,60,2): #stopping limit is exclusive
#     print(j)


# for i in "karan gupta":
#     print(i)


# Ques : Timer in second 
# import time
# for second in range(10,0,-1):
#     print(second)
#     time.sleep(1)  # for stoping timer for 1 sec
# print("Happy birthday!")


# Ques: Nested loops
# row = int(input("Enter the no. of rows: "))
# columns = int(input("Enter the no. of columns: "))
# character = input("Enter the character: ")

# for i in range(row):
#     for j in range(columns):
#         print(character, end="")
#     print()     #for nextline

# Lessons:09 Loop Control Statements
# continue = skips to the next iteration of the loop
# break    = used to terminate the loop entirely
# pass     = does nothing, acts as a placeholder

# while True:
#     name = input("Enter the name: ")
#     if name != "":
#         break

# phone_no = "123-456-789"
# for i in phone_no:
#     if i=="-":
#         continue
#     print(i ,end=" ")

# for i in range(1,11):
#     if i== 3:
#         pass
#     print(i)

# def checkPalidrome(s):
    
#     st = s[ : :-1]
#     return s == st
    
# n=123
# s = str(n)
# print(checkPalidrome(s))


# LISTS = used to store multiple items in a single variable ,elements
#         in a list can be changed ones declared
        # lists are ordered collection of items
# Lists are ordered in which fashion?
# By indices

#         lists are mutable
#         lists are defined by square brackets[]
#         lists can contain different data types
#         lists can be nested
#         lists can be sliced
#         lists can be concatenated
#         lists can be repeated
#         lists can be sorted
#         lists can be reversed || new_list = reversed(list1)

# food = ["dosa","idli","sambhar","pizza"]
# print(food)
# food[0] = "burger"
# print(food[0])
# food.apend("ice cream")
# food.remove("hotdog")
# food.pop()
# food.insert(0,"cake")
# food.sort()

# food.clear()

# for i in food:
#     print(i,end=" ")

# 2D LIST : A list of lists
# drinks = ["coffee" , "soda" , "tea"]
# dinner = ["pizza","hamburger" , "hotdog"]
# dessert = ["cake","ice cream"]

# food = [drinks, dinner ,dessert]
# print(food[1][1])


# TUPLE = collection which is ordered and unchangeable used to 
#         group together related data
# student = ("bro" , 21 , "male")
# print(student.count("bro"))  # to find no. of bro in tuple student
# print(student.index("male"))

# what are difference between tuple and list  and in what cases tuple is used?
# In Python, tuple and list are two types of data structures that can store multiple values. The main differences between them are:

# 1. Immutability: * tuple is immutable, meaning its contents cannot be changed after creation. * list is mutable, meaning its contents can be modified after creation.

# 2. Syntax: * tuple is defined using parentheses () and elements are separated by commas. * list is defined using square brackets [] and elements are separated by commas.

# 3. Performance: * tuple is generally faster and more memory-efficient than list because it is immutable and can be stored in a single block of memory.

# 4. Use cases: * tuple is often used when you need an immutable collection of values, such as: + Returning multiple values from a function. + Representing a point in 2D or 3D space. + Storing a collection of constants. * list is often used when you need a dynamic collection of values that can be modified, such as: + Storing a collection of items that need to be sorted or filtered. + Implementing a stack or queue data structure. + Storing a collection of objects that need to be modified.

# Here are some examples to illustrate the differences:

# Tuple example:

# my_tuple = (1, 2, 3, 4, 5)
# print(my_tuple[0])  # 1
# try:
#     my_tuple[0] = 10  # TypeError: 'tuple' object does not support item assignment
# except TypeError as e:
#     print(e)
# List example:

# my_list = [1, 2, 3, 4, 5]
# print(my_list[0])  # 1
# my_list[0] = 10  # okay!
# print(my_list)  # [10, 2, 3, 4, 5]
# When to use tuple in Python:

# Returning multiple values from a function: When a function needs to return multiple values, it's often more convenient to return a tuple instead of a list.
# def get_user_info():
#     return ("John", 30, "Developer")

# name, age, occupation = get_user_info()
# print(name)  # John
# print(age)  # 30
# print(occupation)  # Developer
# Representing a point in 2D or 3D space: tuple is a natural fit for representing points in 2D or 3D space, as the coordinates are immutable.
# point_2d = (3, 4)
# point_3d = (1, 2, 3)
# Storing a collection of constants: tuple is a good choice for storing a collection of constants, as they cannot be modified accidentally.
# DAYS_OF_THE_WEEK = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
# Performance-critical code: In performance-critical code, using tuple instead of list can provide a small performance boost due to its immutability and memory efficiency.
# In summary, tuple is a good choice when you need an immutable collection of values, while list is a better fit when you need a dynamic collection of values that can be modified.

# for x in student:
#     print(x)
# if "bro" in student:
#     print("bro is here")

# SET : Collection which is unordered, unindexed . no duplicate values
# In Python, a set is an unordered collection data type that is iterable, mutable, and 
# contains unique elements. 
# Definition:
# A set is represented by values enclosed in curly braces {}.
# Sets allow you to work with collections of unique elements.
# Unlike lists, sets do not allow duplicate values.
# Characteristics:
# Unordered: Items in a set do not have a defined order.
# Unchangeable: Once a set is created, its items cannot be changed, but you can add or remove items.
# No duplicates: Sets cannot have two items with the same value.

 
# utensils = {"fork", "spoon" , "knife"}
# dishes = {"bowl","plate","cup","knife"}
# utensils.remove("fork")
# utensils.add("napkin")
# j=0 
# for x in utensils:
#     print(x) 
#     print(j)
#     j+=1
#     # in python increament operator doesn't work use += in place of that
# utensils.clear()
# utensils.update(dishes)

# dinner_table = utensils.union(dishes) # or dishes.union(utensils)
# for x in utensils:
#     print(x)
# for x in dinner_table:
#     print(x)

# print(utensils.difference(dishes)) #things that utensils have and dishes don't
# print("\n")
# print(dishes.difference(utensils)) #things that dishes have and utensils don't
# in c++ in set elements are ordered in increasing order of their values but in python it doesn't happen , am i right?
# in C++, elements in a set are ordered in increasing order of their values. This is because C++ set is implemented as a binary search tree, which ensures that elements are stored in a sorted manner.

# However, in Python, elements in a set are not ordered. This is because Python set is implemented as a hash table, which does not preserve the order of elements.









































# start reading from here

# DICTIONARY : A changeable, unordered collection of unique key:value pairs
#             fast because they use hashing, allow us to access a value quickly

# capitals = {"India":"New Delhi" ,"USA":"Washington DC" ,"China":"Beijing","Russia":"moscow"}
# print(capitals["germany"]) #It will through an error since germany is not in dict 
# print(capitals.get('germany')) #It will not through any error evenif germany is not in dict
# print(capitals.keys())
# print(capitals.values())
# print(capitals.items())
# capitals.update({'germany':'berlin'})
# capitals.update({'USA':'Las Vegas'})

# for key,values in capitals.items():
#     print(key,values , sep=" -> ") 


# capitals.clear()
# if len(capitals)== 0:
#     print("capitals dictionary is empty")
# else:
#     print("capitals dictionary is not empty")

# index operator [] : It gives access to a sequece's element(str,list,tuples)
# name = "Bro Code!"
# if(name[0].islower()):
#     name[0].swapcase()
#     print(name[0])
# else:
#     print(name[0])

# first_name = name[:3].upper()
# last_name = name[4:].lower()
# last_char = name[-1]

# print(first_name)
# print(last_name)
# print(last_char)

# FUNCTIONS : A block of code which is executed only when it is called
# def add(x,y):
#     z = x+y
#     print(z)

# add(4,3)
# add(45,5)

# def hello(first_name,last_name):
#     print("hello" + first_name + last_name)

# return statement = Functions send Python values/objects back to the caller.
#                    These values/objects are known as the function's return value.

# def fun(x,y):
#     return (x+y)

# print(fun(2,4))

# Keyword arguments = arguments preceded by an identifier when we pass them to a function.The order 
#                     of the arguments doesn't matter , unlike positional arguments python knows 
#                     the names of the arguments that our function receives.


# def hello(first,middle,last):
#     print("hello " + first + middle +last)

# hello("mr. ","Captain ","America")
# hello("America ","Captain ","mr." )
# hello(last = "America",first = "Mr. ", middle = "Captain ")

# nested function calls = Function calls inside other function calls innermost function calls 
#                         are resolved first returned value is used as argument for the next 
#                         outer function

# print(round(abs(float(input("Enter a whole positive no: ")))))

# Scope = The region that a variable is recognized. A variable is only available
#         from inside the region it is created. A global and locally scoped versions of a 
#         variable can be created.


# name = "Bro" #global scope(available inside and outside function)
# def display_name():
#     name = "Meta"
#     return  name

# print(display_name())
# print(name)
# complited till 2:12 

# *args = parameter that will pack all arguments into a tuple usefull so that a function can 
#        accept a varying amount of arguments. Here in place of arguments anything can be written 
#        but '*' should be applied  

# def add(*argument):
#     sum=0
#     for i in argument:
#         sum += i
#     return sum
    
# print(add(1,2,3,4,5,6)) 

# **kwargs = parameters that will pack all arguments into a dictionary useful so that a 
#            function can accept a varying amount of keywords arguments.

# def hello(**kwargs):
#     print("hello "+ kwargs["first"]+ " "+kwargs['last'])
#     for key,value in kwargs.items():
#         print(value,end=" ")

# kwargs is not necessary in place of kwargs anything can be written like names, arguments,abc,etc.
# important thing is those two asterisk **

# hello(title="mr.",first="Bro",middle="Dude" ,last="Code")

# str.format() = optimal method that gives users more control when displaying outputs

# animal = "cow"
# item = "moon"

# print("The "+animal+" jumped over the "+item)
# print("The {} jumped over the {}".format(animal,item))
# print("The {1}jumped over the {0}".format(animal,item)) #positional arguments
# print("The {animal} jumped over the {animal}".format(animal = "cow",items = "moon"))


# name = "Bro"
# print("Hello, my name is {}".format(name))
# print()
# print("Hello, my name is {:10},Nice to meet you".format(name)) #Hello, my name is Bro       ,Nice to meet you
# print()
# print("Hello, my name is {:<10},Nice to meet you".format(name))#left of space Hello, my name is Bro       ,Nice to meet you
# print()
# print("Hello, my name is {:>10},Nice to meet you".format(name))#right of space Hello, my name is        Bro,Nice to meet you
# print()
# print("Hello, my name is {:^10},Nice to meet you".format(name))#middle of space Hello, my name is    Bro    ,Nice to meet you

# number = 3.14159
# n=10000
# print("The number pi is {:.4f}".format(number))  #3.14  #here f is a floating point notation or fixed point number

# num = 458.541315
# print('%.2f' % num)

# print("The number pi is {:.3f}".format(number))  #3.142
# print("The number is {:b}".format(n)) #n should be decimal to binary
# print("The number is {:,}".format(n)) #n should be decimal  #10,000
# print("The number is {:o}".format(n)) # to octal

# num = 8
# print('%o' % num)   #another method for converting decimal to octal

# print("The number is {:X}".format(n)) # n to hexdecimal
# print("The number is {:E}".format(n)) # n to scientification notation

# "{:.2f}"


# import random module at the top
# import random

# n = random.randint(1,9)
# x = random.randint(1,6)
# print(x) #pick a random number b/w 1 and 6

# y = random.random()
# print(y)  # pick a random number b/w 0 and 1

# myList = ['rock','paper','scissors']
# z = random.choice(myList)
# print(z) # choose from myList
# choice() is an inbuilt function in Python programming language that 
# returns a random item from a list, tuple, or string.

# cards = [1,2,3,4,5,6,7,8,9,"J","K","Q","A"]
# random.shuffle(cards)
# print(cards)




# Exception handling in python
# exception: events detected during execution that interrupt the flow of a program

# try:
#     numerator = int(input("Enter a number to divide: "))
#     denominator = int(input("Enter a number to divide by: "))
#     result = numerator / denominator
#     # print(result)
# except ZeroDivisionError as e:
#     print(e)
#     print("you can't divide by zero")
# except ValueError as e:
#     print(e)
#     print("enter only number ")
# except Exception as e:
#     print(e)
#     print("Something went wrong :(")
# else:
#     print(result)  #if no exception then else will run
# finally: # it is always at the end ,it will run always whether exception occur or not
#     print("This willl always execute")


# ------------ Basics 3 till here











# file detection

# In Python, you can create a file in several ways:

# Using the open() function:
# with open("filename.txt", "w") as f:
#     # file is created and opened in write mode
#     pass
# This will create a new file called filename.txt in the current working directory. The "w" mode
#  specifies that the file should be opened in write mode, which will create the file if it doesn't
#  exist and if exist then erase all content in it.

# Using the open() function with the x mode:
# try:
#     with open("filename.txt", "x") as f:
#         # file is created and opened in exclusive creation mode
#         pass
# except FileExistsError:
#     print("File already exists")
# This will create a new file called filename.txt in the current working directory, but only
#  if the file doesn't already exist. If the file already exists, a FileExistsError exception
#  will be raised.

# Using the os module:
# import os
# os.mknod("filename.txt")
# This will create a new file called filename.txt in the current working directory.

# Using the pathlib module:
# import pathlib
# pathlib.Path("filename.txt").touch()
# This will create a new file called filename.txt in the current working directory.

# Note: In all cases, you need to replace "filename.txt" with the desired name and path of the file you want to create.

# Also, you can specify the file mode as follows:

# "w": write mode (creates the file if it doesn't exist, truncates the file if it exists)
# "a": append mode (creates the file if it doesn't exist, appends to the file if it exists)
# "x": exclusive creation mode (creates the file if it doesn't exist, raises an error if it exists)
# "r": read mode (opens the file for reading, raises an error if the file doesn't exist)


# import os

# # os.path.getsize(path): Returns the size of the file in bytes.

# path = "D:\\text.txt"

# if os.path.exists(path):
#     print("That location exists")
#     if os.path.isfile(path):
#         print("That is a file")
#     elif os.path.isdir(path):
#         print("That is a directory")
# else:
#     print("Location doesn't exist")


# reading a file in python

# here since the file is in this directory then we have simply written the name of the file
# else w'll be writing the whole address location of the file 


# with open('temp.txt') as file:   # with open will close the file automaticallly after it had 
#     print(file.read())           # been opened
# meaning of read according to me is to read file by python and print the content in the file

# print(file.closed)  # it will return whether the file is closed or not

# try:
#     with open('temp.txt') as file:
#         print(file.read())
# except FileNotFoundError:
#     print("File not found :(")


# write a  file in python

# text = "Yoooooooo\nThis is some text\n Have a good one"
# with open('temt.txt', 'w') as file:  # 'w' stands for write
#     file.write(text)

# page="now we are going to appned some text in this already written text"
# with open('temt.txt','a') as file: # here a is for appending the text in page 
#     file.write(page)


# copying the file

# copyfile() = copies content of a file
# copy() = copy file permission as well  = copyfile()+permission mode + destination can be a directory
# copy2() = copy()+copies metadata (file's creation and modification times)

# import shutil
# shutil.copyfile('temp.txt','temt.txt') #source,destination(src,dst) if the file will not be in our directory then give the whole path to the file 

# move file using python
# import os
# source = "temp.txt"
# destination = "C:\\Users\\admin\\Desktop\\temp.txt"
# # we have used and using double slash because of string 

# try:
#     if os.path.exists(destination):
#         print("There is already a file")
#     else:
#         os.replace(source,destination)
#         print(source+" was moved")
# except FileNotFoundError:
#     print(source + " was not found")



# delete file using python
# import os 
# import shutil
# path = "text.txt"


# try:
#     os.remove(path)         #delete a file
#     # os.rmdir(path)          #delete an empty directory and can't delete a directory containg files
#     # shutil.rmtree(path)     #delete a directory containing files (remove tree)
# except FileNotFoundError:
#     print("That file was not found")
# except PermissionError:
#     print("That file was not found")
# except OSError:
#     print("You cannot delete that using that function")
# else:
#     print(path + " was deleted")







# module = a file containing python code.it may contain functions , classes,etc.
# used with modular progamming, which is to separate a program into parts

# import message
# message.hello()
# message.bye()

# import message as msg  #to reduce the typing
# msg.hello()
# msg.bye()

# from message import hello,bye
# hello()
# bye()

# from message import *
# hello()


# rock paper scessiors Game
# import random

# while True:
#     choices = ["rock", "paper", "scissors"]
#     computer = random.choice(choices)
#     user = input("Do you choose rock, paper or scissors? ").lower()
#     while user not in choices:
#         user = input("Invalid input. Please enter rock, paper or scissors: ").lower()
#     print("Computer chose " + computer)
#     if user == computer:
#         print("Both players selected "+ user +". It's a tie!")
#     elif user == "rock":
#         if computer == "scissors":
#             print("computer: ",computer)
#             print("user: ",user)
#             print("You Win")
#         if computer == "paper":
#             print("computer: ",computer)
#             print("user: ",user)
#             print("You lose")
#     elif user == "scissors":
#         if computer == "paper":
#             print("computer: ",computer)
#             print("user: ",user)
#             print("You Win")
#         if computer == "rock":
#             print("computer: ",computer)
#             print("user: ",user)
#             print("You lose") 
#     elif user == "paper":
#         if computer == "scissors":
#             print("computer: ",computer)
#             print("user: ",user)
#             print("You lose")
#         if computer == "rock":
#             print("computer: ",computer)
#             print("user: ",user)
#             print("You lose") 

#     play_again = input("Play again? (yes/no): ").lower()
#     if play_again == "no":
#         break

# print("Bye!")



# New Quiz Game

# def new_game():


#     guesses = []
#     correct_guesses = 0
#     question_num = 1

#     for key in Question:
#         print("----------------------------")
#         print(key)
#         for i in options[question_num-1]:
#             print(i)
#         guess = input("Enter (A, B, C, or D): ").upper()
#         guesses.append(guess)
#         correct_guesses += check_answer(Question[key], guess)
#         question_num += 1
#     display_score()


# def check_answer(answer,guess):
#     if answer == guess:
#         print("Correct!")
#         return 1
#     else:
#         print("Sorry, that's incorrect. The correct answer is " + answer)
#         return 0

# def display_score(correct_guesses,guesses):
#     print("-------------------------------")
#     print("RESULTS")
#     print("------------------------------------")
#     print("Your answers: ",end="")
#     for i in Question:
#         print(Question.get(i),end=" ")
#     print()

#     print("Guesses: ", end="")
#     for i in guesses:
#         print(i,end="")
#     print()

# #-------------------------------------------------------- 
# def play_again():
#     response = input("Do you want to play again? (yes or no): ")
#     response = response.upper()

#     if response == "YES":
#         return True
#     else:
#         return False
# # -------------------------

# Question = {
#     "Who created python?: ":"A",
#     "what year was python created?: ":"B",
#     "Python is tributed to which comedy group?: ":"C",
#     "Is the Earth round?: ":"A",
# }

# options = [["A. Guide to Rossue","B. Elon Musk","C. Mr. Mark","D. Bill Gates"],
#          ["A. 1984","B.1991","C.2000","D.2010"],
#          ["A. Lonely Island","B.Smosh","C.Monty Python","D. SNL"],
#          ["A. True","B.False","C.sometimes","D.What's Earth?"]]

# new_game()

# while play_again():
#     new_game()

# print("Byeeee")



# ####### object oriented Programming ###############
# from car import Car

# car_1 = Car("Chevy","corvette",2021,"blue")
# car_2 = Car("Ford","mustang",2022,"Red")

# car_1.wheel = 2
# print(car_1.color)
# car_1.drive()
# car_2.stop()


# class Animal:
#     alive = True
#     def eat(self):
#         print("This animal is eating")

#     def sleep(self):
#         print("This animal is sleeping")

# class Rabbit(Animal):
#     def running(self):
#         print("this rabbit is running")
# class Fish(Animal):
#     def swim(self):
#         print("fish is swimming")
# class Hawk(Animal):
#     def flying(self):
#         print("this hawk is flying")

# rabbit = Rabbit()
# fist = Fish()
# hawk = Hawk()

# print(rabbit.alive)
# fist.eat()
# hawk.sleep()

# hawk.flying()
# fist.swim()



# multiLevel inheritance = when a derived (child) class inherits another derived (child) class

# class Organism:
#     alive = True

# class Animal(Organism):
#     def eat(self):
#         print("This animal is eating")

# class Dog(Animal):
#     def bark(self):
#         print("This dog is barking")

# dog = Dog()
# print(dog.alive)
# dog.eat()


# multiple inheritance :when a child class is derived from more than one parent class


# class Prey:
#     def flee(self):
#         print("This animal flees")

# class Predator:
#     def hunt(self):
#         print("This animal hunts")

# class Rabbit(Prey):
#     pass
    
# class Hawk(Predator):
#     pass

# class Fish(Prey,Predator):
#     pass

# rabbit = Rabbit()
# hawk = Hawk()
# fish = Fish()

# rabbit.flee()
# hawk.hunt()
# fish.flee()
# fish.hunt()


# # Method overriding
# class Animal:
#     def eat(self):
#         print("This animal is eating")

# class Rabbit(Animal):
#     def eat(self):
#         print("This rabbit is eating a carrot")

# rabbit = Rabbit()
# rabbit.eat()


# Method chaining in python
# It is ,calling multiple methods sequentially, each call performs an action 
# on the same object and returns self

# class Car:
#     def turn_on(self):
#         print("You start the engine")
#         return self
        
#     def drive(self):
#         print("You drive the car")
#         return self
    
#     def brake(self):
#         print("You step on the brakes")
#         return self
    
#     def turn_off(self):
#         print("You turn off the engine")
#         return self

# car = Car()

# # car.turn_on()
# # car.drive()


# # car.turn_on().drive() # method chaining 
# # when we call a method in python if there is nothing that is returned ,then python will return 
# none

# car.turn_on().drive().brake().turn_off()  # can also do like this but it will be difficult to read
# car.turn_on()\
#     .drive()\
#     .brake()\
#     .turn_off()

# \ is the line continuation character

# SUPER FUNCTION
# The super() function is used to access to methods and properties of 
# a parent or sibling class
# The super() function returns a proxy object that allows you to call methods of a parent class.
# It is typically used to call the constructor of a parent class from the constructor of a child class

# __init__ : It is a constructor which is always called by python automatically when an object is instantiated
# from a class.
# self : The self parameter is a reference to the current instance of the class, and is used to 
# access variables that belongs to the class.

# class Student:
    # class attribute:same for every student
    # college_name = "ABC College"

    # default constructor
    # def __init__(self):
    #     pass

    # name and constructor are different for different students
    # parameterised constructor
    # def __init__(self,name,marks):
    #     self.name = name
    #     self.marks = marks

    # methods of class student ,first parameter is always self whether 
    # we use it or not
#     def hello(self):
#         print("Welcome",self.name)
# s1 = Student("karan",97)
# print(s1.name , s1.marks)



# class Rectangle():
    
#     def __init__(self,length,width):
#         self.length = length
#         self.width = width

# class Square(Rectangle):
#     def __init__(self,length,width):
#         super().__init__(length,width)

#     def area(self):
#         return self.length*self.width
     

# class Cube(Rectangle):
#     def __init__(self,length,width,height):
#         super().__init__(length,width)
#         self.height = height

#     def volume(self):
#         return self.length*self.width*self.height


# How abstract class works in python like a ghost class
# prevents a user from creating an object of that class
# compels a user to override abstract methods in a child class

#abstract class = a class which contains one or more abstract methods
# abstract method = a method that has a declaration but does not have an impletation
# for making a class to be an abstract class we have to import abc(abstract based class)

# from abc import ABC,abstractmethod

# class Vehical(ABC):

#     @abstractmethod
#     def go(self):
#         pass

#     @abstractmethod
#     def stop(self):
#         pass

# # now we can't make any object of the Vehical class since the Vehical class is now an abstract class
# # so we can't not provide any physical form 

# class Car(Vehical):
    
#     def go(self):
#         print("You drive the car")

#     def stop(self):
#         print("Stop the Car")

# class Motorcycle(Vehical):
#     def go(self):
#         print("You ride the motorcycle")

#     def stop(self):
#         print("Stop the motorCycle")

# vehicle = Vehical() # since it is an abstracct class
# car = Car()
# car.go()
# motorcycle = Motorcycle()



# How we can objects as arguements

# class Car:
#     color = None

# # change_color function is not in Car class it is outside of car class

# def change_color(car,color):
#     car.color = color

# car_1 = Car()
# car_2 = Car()
# car_3 = Car()

# change_color(car_1,"red")
# change_color(car_2,"blue")
# change_color(car_3,"green")

# print(car_1.color)
# print(car_2.color)
# print(car_3.color)

# DUCK Typing :it is a concept where the class of an object is less important
# than the methods/attributes class type is not checked if minimum methods/attributes are
# present 
# "If it walks like duck, and it quacks like a duck, then it must be a duck" 



# now read from here
# static methods:Methods that don't use the self parameter
# (work at class level)

# class Student:
#     @staticmethod   #decorator
#     def college():
#         print("ABC College")

# Decorator allow  us to wrap another function in order to extend the behavious
# of the wrapped function, without permanently modifying it

# Abstraction : 
# Hiding the implementation details of a class and only showing the essential features to the user

# class Car:
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.clutch = False

#     def start(self):
#         self.clutch = True
#         self.acc = True
#         print("Car is started")  # Now in terminal only "Car is started" will be printed
        # and the implementation details will be hidden like acc and clutch ko true kiya
        # this is abstraction


# Encapsulation:
# Wrapping data and functions into a single unit(object).
# abhi tak encapsulation hi to karte aaye h ek class create ki uske ander contructor adn methods 
# banaye and unke ander data dala
    
# class Account:
#     def __init__(self, account_no, balance):
#         self.account_no = account_no
#         self.balance = balance
        
#     def debit(self,amount):
#         if amount > self.balance: 
#             print("Insufficient balance")
#         else:
#             self.balance = self.balance - amount
#             print(amount," has been debited successfully")
#             print("Available balance :",self.balance)
    
#     def credit(self,amount):
#         self.balance = self.balance + amount
#         print(amount," has been credited successfully")
#         print("Available balance",self.balance)

# user1 = Account(12345,10000)
# user1.debit(4000)

# del keyword:used to delete object properties or object itself
# class hospital:
#     def __init__(self,addmited,feespaid):
#         self.addmitted = False
#         self.feespaid = False

# s1 = hospital(True,True)
# del s1

# class Account:
#     def __init__(self,acc_no,acc_pass):
#         self.acc_no = acc_no
#         self.__acc_pass = acc_pass  #by applying __ before the acc_pass ,it has 
#         #made private and now it can't be accessed outside the class, it can only be accessedd in the class

#     def reset_pass(self):
#         print(self.__acc_pass)

# acc1 = Account("12345","abcde")
# print(acc1.acc_no)
# acc1.reset_pass()
# # print(acc1.reset_pass())
# print(acc1.__acc_pass)


# class Person:
#     __name = "anonymous" # name is private

#     def __hello(self): #hello function is private and only class 
#         print("hello person!")      #members can access this method

#     def welcome(self):
#         self.__hello()

# p1 = Person()  #this will run __hello method because welcome will be called
# and private methods and variables can only be accessed by class methods

# Private(like) attributes and methods
# conceptual implementations in python
# Private attributes & methods are meant to be used only within the class and are not accessible 
# from outside the class

# INHERITANCE
# When one class (childClass) derives properties and methods of another class(parent / base)
#  Single inheritance, multi-level inheritance ,multiple inheritance .studied before

# Super method:it is used to access the methods of parent class or sibling class
# class Car:
#     def __init__(self,type):
#         self.type = type

#     @staticmethod
#     def start():
#         print("car Started...")

#     @staticmethod
#     def stop():
#         print("Car stopped..")

# class ToyotaCar(Car):
#     def __init__(self,name,type):
#         super().__init__(type)  #agar self.type = type karte to wo to toyota car ke liye hi hota
#         self.name = name      # but here we want to give type in parent class constructor


# car1= ToyotaCar("pirus","electric")
# print(car1.type)

# CLASS Method
# A class method is bound to the class & receives the class as an implicit
# first argument

# Note-static method can't access or modify class state and generally for utility
# since it does not take any self attribute so that it may change something.

# class Person:
#     name ="anonymous"
    
#     def changeName(self,name):
#         Person.name = name  # agar yahan par self.name = name likhete h then changeName method ke ander 
#         # alag se ek attribute by naam name ban jayega but here we have used Person.name =name ,yahan par 
#         # alag se kuch nhi banega ye Person class attribute name me hi change karega

#         # same results that is class attribute can be changed also by 
#         self.__class__.name = "rahul kumar"

#         # same results that is class attribute can be changed also by 
#         @classmethod          #decorator
#         def rename(cls,name): #it can change the attributes of class,first arguement is a class
#             cls.name = name


# p1 = Person()
# p1.changeName("rahul Kumar")
# print(p1.name)
# print(Person.name)


# # 1. static method  :
# # 2. class method  (cls )
# # 3. instance method  (self)

# Property
# we use @property decorator on any method in the class to use the method as a property

# class Student:
#     def __init__(self,phy,chem,math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math
#         self.percentage = str((self.phy + self.math + self.chem) / 3) + "%" #yahan percentage ek baar calc hoke store ho jayegi until it is hanged manually

#     def calcPercentage(self):
#         self.percentage = str((self.phy + self.chem + self.math) /3) + "%"

#     @property  # by using property decorator our percentage will also change when any attribute changes
#     def percentage(self):
#         return str((self.phy + self.chem + self.math) / 3) +"%"

# stu1 = Student(86,87,88)
# print(stu1.percentage)

# stu1.phy = 34           # but till here percentage has bee calculated so it will not be changed ,it is problem
# print(stu1.percentage)
# # to resolve this issue we can function to calculate percentge and call that function always
# #  when any no. is changed

# stu1.calcPercentage()
# print(stu1.percentage)

# # but here we can also use property decorator
# # by using property decorator our percentage will also change when any attribute changes

# POLYMORPHISM
# When the same operator is allowed to have different meaning according to the context.
# Example : operator overloading 
# + operator can be used for addition of two numbers or for concatenation of two strings 
# or for merging of two list


# it is the ability of an object to take on multiple forms
# it is achieved through method overriding or method overloading
# method overriding is when we have same method name in parent and child class
# method overloading is when we have same method name but different parameters

# class Complex:
#     def __init__(self,real,imag):
#         self.real = real
#         self.imag = imag

#     def displayNum(self):
#         print(self.real,"i + ",self.imag ,"j")

#     # def add(self,num2):
#     #     newReal = self.real + num2.real
#     #     newImag = self.imag + num2.imag
#     #     return Complex(newReal,newImag)

#     def __add__(self,num2):
#         newReal = self.real + num2.real
#         newImag = self.imag + num2.imag
#         return Complex(newReal,newImag)

#     def __sub__(self,num2):
#         newReal = self.real - num2.real
#         newImag = self.imag - num2.imag
#         return Complex(newReal,newImag)



# x = Complex(2,3)
# x.displayNum()
# y = Complex(6,9)
# y.displayNum()

# # z = x.add(y) now this will not work
# # z = x+y # this will work after making our function as dunder  function
# z = x-y
# z.displayNum()

# but we want that we could add number by using simply + operator but for this
# no class is defined in python

# so for doing so we have to use dunder functions
# OPERATORS & DUNDER FUNCTIONS
# a+b       #addition          a.__add__(b)   => these are dunder function
# a-b       #substraction      a.__sub__(b)
# a*b       #multiplication    a.__mul____(b)
# a/b       #division          a.__truediv____(b)
# a%b       #modulus          a.__mod____(b)


# class Circle:

#     # pi = "{0:.4f}".format(22/7)

#     def __init__(self,r):
#         self.radius = r

#     def area(self):
#         print((22/7)*self.radius*self.radius)
    
#     def perimeter(self):
#         print(2*(22/7)*self.radius)
    
# # print(Circle.pi)
# c1 = Circle(7)
# c1.area()
# c1.perimeter()
# # print(c1.perimeter())



# class Employee:
#     def __init__(self,role,dept,salary):
#         self.role = role
#         self.dept = dept
#         self.salary = salary

#     def showDetails(self):
#         print("role = ",self.role)
#         print("dept = ",self.dept)
#         print("salary = ",self.salary)

# class Engineer(Employee):
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer","IT","75000")

# engineer1 = Engineer("Mark",37)
# engineer1.showDetails()

    

# class Order:
#     def __init__(self,item,price):
#         self.item = item
#         self.price = price

#     def __gt__(self,order2):
#         return self.price > order2.price


# order1 = Order(5,30)
# order2 = Order(10,40)
# print(order1 > order2)



# # Guess random number
# import random

# target = random.randint(1,100)
# yes = True
# def guess_random_number():
#     print("Let's play the game!")
#     while True:
#         guess = int(input("Guess a number between 1 and 100: "))
#         if guess == target:
#             print("You got the correct guess")
#             reply = input("Do You want to play again say : (Yes/No)").upper()
#             if reply == "YES":
#                 guess_random_number()
#             else:
#                 print("Bye, Have a nice day")
#                 yes = False
#                 break
#         elif guess < target:
#             print("Too low! Try again.")
#         else :
#             print("Too high! try again")
# if yes == True:
#     guess_random_number()



# STATIC TYPING AND DYNAMIC TYPING 
# like in c and c++ we have to define like this is int ,float,... but 
# here in python we don't to define anything like this is integer or float ,...
# evrything is dynamic in python where as in c and c++ we have static typing
# like every thing must be defined


# sort() method = used with list
# sorted() function = used with list,tuple,set,dict
# sort() method is used to sort the list in-place, meaning it changes the original list.
# sorted() function returns a new sorted list and leaves the original list unaffected.
# sort() method returns None, sorted() function returns a new sorted list.
# sort() method can only be used with lists, sorted() function can be used with lists,
# tuples, sets, dictionaries, etc.

# sorted function()= https://www.geeksforgeeks.org/python-sorted-function/ 
# 
# map function , filter function ,reduce function list comprehensions,dictionary comprehensions
# , zip functions, if name == '__main__'




# SHIDHARTHAN ML PYTHON BASICS
# Immutable object: int ,float, string, bool, tuple
# Mutable object: list, dict, set, bytearray, buffer, user-defined classes

# list1 = [1,2,3,4,5]
# list2 = [6,77,8,9]
# combined_list= list1+list2
# print(combined_list) #[1, 2, 3, 4, 5, 6, 77, 8, 9] 


# # converting list to a tuple
# tuple1 = tuple(list1)
# print(tuple1)

# set = {1,2,3,4,6}
# # convert list to a set
# set1 = set([1,2,3,4,6])

# Identity operator  : is ,  is not
# x = 4
# y=5
# print(x==y)

# membership operator: in, not in
# a= 5
# b = 10
# list = [5,4,3,2]
# print(a in list)
# print(b in list)