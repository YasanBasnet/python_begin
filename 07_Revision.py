
# Python Revision Practice//
# Basic Python to Dictionaries and Sets..//


# 1. Python Introduction

print("Hello World")

name = "Yasan"
college = "Everest Engineering College"
semester = 5

print("My name is", name)
print("College:", college)
print("Semester:", semester)

print("\nMultiplication Table")

number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)

length = 10
breadth = 5

area = length * breadth
print("Area of rectangle:", area)

user_name = input("Enter your name: ")
print("Welcome", user_name)


# 2. Basic Python

print("\nBasic Python Operations")

a = 20
b = 10

print("Sum =", a + b)
print("Difference =", a - b)
print("Product =", a * b)
print("Division =", a / b)
print("Remainder =", a % b)

# Swapping two numbers

x = 15
y = 25

temp = x
x = y
y = temp

print("After swapping:")
print("x =", x)
print("y =", y)

# Simple interest

p = 10000
r = 5
t = 2

si = (p * r * t) / 100
print("Simple Interest:", si)

# Celsius to Fahrenheit

celsius = 30
fahrenheit = (celsius * 9 / 5) + 32

print("Temperature in Fahrenheit:", fahrenheit)

# Average of five numbers

n1 = 10
n2 = 20
n3 = 30
n4 = 40
n5 = 50

avg = (n1 + n2 + n3 + n4 + n5) / 5
print("Average:", avg)


# 3. Variables and Data Types

print("\nVariables and Data Types")

student_name = "Yasan"
age = 22
height = 5.7
is_student = True

print(student_name, type(student_name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))

# Type conversion

num = "100"
num = int(num)

print("Converted number:", num)
print(type(num))

value = 50
value = float(value)

print("Converted value:", value)
print(type(value))

# Taking age from user

my_age = int(input("Enter your age: "))
print("Your age is:", my_age)

# Total price of products

price1 = 100
price2 = 200
price3 = 300

total = price1 + price2 + price3

print("Total price:", total)


# 4. Strings and Conditional Statements

print("\nStrings and Conditional Statements")

# Reverse a string

word = "Python"
print("Original word:", word)
print("Reversed word:", word[::-1])

# Count characters

text = "Programming"
print("Total characters:", len(text))

# Check palindrome

word = input("Enter a word: ")

if word == word[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")

# Count vowels

text = input("Enter a sentence: ")
vowels = "aeiouAEIOU"
count = 0

for letter in text:
    if letter in vowels:
        count = count + 1

print("Total vowels:", count)

# Even or odd

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# Find the largest number

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print("Largest number is:", a)
elif b > a and b > c:
    print("Largest number is:", b)
else:
    print("Largest number is:", c)

# Check leap year

year = int(input("Enter a year: "))

if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")

# Grade calculation

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Fail")

# Simple login system

username = input("Enter username: ")
password = input("Enter password: ")

if username == "yasan" and password == "12345":
    print("Login successful")
else:
    print("Invalid username or password")


# 5. Lists and Tuples

print("\nLists and Tuples")

numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print("Numbers:", numbers)
print("Largest number:", max(numbers))
print("Smallest number:", min(numbers))
print("Sum:", sum(numbers))

average = sum(numbers) / len(numbers)
print("Average:", average)

# Remove duplicate values

numbers = [10, 20, 10, 30, 20, 40]
new_numbers = list(set(numbers))

print("After removing duplicates:", new_numbers)

# Sorting a list

marks = [45, 80, 60, 30, 90, 70]

marks.sort()
print("Ascending order:", marks)

marks.sort(reverse=True)
print("Descending order:", marks)

# Find second largest number

numbers = [10, 50, 30, 80, 20, 70]

numbers = list(set(numbers))
numbers.sort()

if len(numbers) >= 2:
    print("Second largest:", numbers[-2])
else:
    print("Second largest number is not available")

# Tuple operations

fruits = ("Apple", "Banana", "Mango", "Orange", "Grapes")

print("Fruits:", fruits)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

# Convert list into tuple

my_list = [10, 20, 30, 40]
my_tuple = tuple(my_list)

print("Converted tuple:", my_tuple)

# Convert tuple into list

my_tuple = (10, 20, 30, 40)
my_list = list(my_tuple)

print("Converted list:", my_list)


# 6. Dictionaries and Sets

print("\nDictionaries and Sets")

student = {
    "name": "Yasan",
    "age": 22,
    "marks": 85
}

print("Student details:", student)

# Add a new value

student["college"] = "Everest Engineering College"
print("After adding:", student)

# Update marks

student["marks"] = 90
print("After updating:", student)

# Delete a value

del student["age"]
print("After deleting:", student)

# Display keys and values

print("Keys:", student.keys())
print("Values:", student.values())

# Count character frequency

text = "programming"
frequency = {}

for letter in text:
    if letter in frequency:
        frequency[letter] = frequency[letter] + 1
    else:
        frequency[letter] = 1

print("Character frequency:", frequency)

# Set operations

set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference:", set1 - set2)

# Remove duplicates using set

numbers = [10, 20, 10, 30, 20, 40, 50, 40]

unique_numbers = list(set(numbers))

print("Original list:", numbers)
print("List without duplicates:", unique_numbers)


# End of Python Revision Practice..

print("\nPython revision completed!")
