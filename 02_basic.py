
# ==========================================
# Python Learning - Day 02
# Topics: Conditions, Loops, and Patterns
# ==========================================

# 1. Check Even or Odd Number

number = int(input("Enter a number: "))

if number % 2 == 0:
    print(number, "is an Even Number")
else:
    print(number, "is an Odd Number")


# 2. Find the Largest Among Three Numbers

a = 25
b = 45
c = 15

if a >= b and a >= c:
    print("Largest number is:", a)
elif b >= a and b >= c:
    print("Largest number is:", b)
else:
    print("Largest number is:", c)


# 3. Print Numbers from 1 to 20

print("\nNumbers from 1 to 20:")

for i in range(1, 21):
    print(i, end=" ")


# 4. Print Even Numbers from 1 to 50

print("\n\nEven Numbers:")

for i in range(1, 51):
    if i % 2 == 0:
        print(i, end=" ")


# 5. Multiplication Table

number = 5

print("\n\nMultiplication Table of", number)

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# 6. Calculate Sum of First 100 Numbers

total = 0

for i in range(1, 101):
    total += i

print("\nSum of First 100 Numbers:", total)


# 7. Factorial of a Number

number = 5
factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("\nFactorial of", number, "is:", factorial)


# 8. Reverse a Number

number = 12345
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10

print("\nReversed Number:", reverse)


# 9. Break Statement

print("\nBreak Example:")

for i in range(1, 11):
    if i == 6:
        break
    print(i)


# 10. Continue Statement

print("\nContinue Example:")

for i in range(1, 11):
    if i == 5:
        continue
    print(i)


# 11. Star Pattern

print("\nStar Pattern:")

for i in range(1, 6):
    print("*" * i)


# 12. Number Pattern

print("\nNumber Pattern:")

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# 13. Check Positive, Negative or Zero

number = -10

if number > 0:
    print("\nPositive Number")
elif number < 0:
    print("\nNegative Number")
else:
    print("\nZero")


# 14. Count Numbers Using While Loop

count = 1

while count <= 10:
    print("Count:", count)
    count += 1


# 15. Check Leap Year

year = 2024

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("\n", year, "is a Leap Year")
else:
    print("\n", year, "is not a Leap Year")


print("\n===== Day 02 Completed Successfully! =====")

