
# Python Program: Loop Control Practice
# Using for loop, continue, break, if-else

print("=" * 50)
print("       PYTHON LOOP CONTROL PROGRAM")
print("=" * 50)

# 1. Print numbers from 1 to 50
print("\n1. Numbers from 1 to 50")
for i in range(1, 51):
    print(i, end=" ")

# 2. Skip number 5
print("\n\n2. Skip number 5")
for i in range(1, 11):
    if i == 5:
        continue
    print(i, end=" ")

# 3. Skip even numbers
print("\n\n3. Print only odd numbers")
for i in range(1, 21):
    if i % 2 == 0:
        continue
    print(i, end=" ")

# 4. Skip odd numbers
print("\n\n4. Print only even numbers")
for i in range(1, 21):
    if i % 2 != 0:
        continue
    print(i, end=" ")

# 5. Skip multiples of 5
print("\n\n5. Skip multiples of 5")
for i in range(1, 51):
    if i % 5 == 0:
        continue
    print(i, end=" ")

# 6. Stop the loop at 15
print("\n\n6. Stop when number reaches 15")
for i in range(1, 21):
    if i == 15:
        break
    print(i, end=" ")

# 7. Skip 5 and stop at 15
print("\n\n7. Skip 5 and stop at 15")
for i in range(1, 21):
    if i == 5:
        continue
    if i == 15:
        break
    print(i, end=" ")

# 8. Find sum of numbers from 1 to 100
print("\n\n8. Sum of numbers from 1 to 100")
total = 0

for i in range(1, 101):
    total += i

print("Total:", total)

# 9. Find sum of odd numbers
print("\n9. Sum of odd numbers from 1 to 50")
total = 0

for i in range(1, 51):
    if i % 2 == 0:
        continue
    total += i

print("Odd number sum:", total)

# 10. Multiplication table
print("\n10. Multiplication Table")
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)

# 11. Check prime number
print("\n11. Prime Number Checker")
number = int(input("Enter a number: "))

if number <= 1:
    print("Not a prime number")
else:
    is_prime = True

    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print(number, "is a prime number")
    else:
        print(number, "is not a prime number")

# 12. Count positive and negative numbers
print("\n12. Positive and Negative Number Counter")

positive = 0
negative = 0
zero = 0

for i in range(1, 6):
    num = int(input("Enter number: "))

    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zero += 1

print("Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zeros:", zero)

# 13. Student marks analysis
print("\n13. Student Marks Analysis")

marks = [85, 35, 90, 25, 75, 60, 30, 95]

for mark in marks:
    if mark < 40:
        print(mark, "- Failed (Skipped)")
        continue

    print(mark, "- Passed")

# 14. Print a star pattern
print("\n14. Star Pattern")

for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()

# 15. Final message
print("\n" + "=" * 50)
print("       PROGRAM COMPLETED SUCCESSFULLY")
print("=" * 50)
