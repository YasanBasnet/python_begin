# str1 = "This is a string"
# str2 = 'Yasan '
# str3 = """this is a string"""
# print(str1)
# print(str1 + str2 + str3)
# print(len(str1))
# # indexing
# ch = str1[0]
# print(ch)

# # slicing
# str = "Yasan Basnet"
# print(str[1:5])
# print(str[-3:-1 ])

# # String Functions
# str = " I am studying python."
# print(str.endswith("on."))
# print(str.capitalize())
# print(str.replace("o","a"))
# print(str.find("o"))
# print(str.count("am"))
# # WAP to input user's firstname and print its length
# str4 = input("Enter your firstname")
# print(len(str4))
# #WAP to find the occurance of '$' in a string
# str5 ="yasan $ basnet $"
# print(str5.count("$"))
# # Conditional Statements
# age = int(input("Enter your age"))
# if(age>=18):
#     print("You are eligible of voting")
# elif(age>60):
#     print("You can vote through the help through other ")
# else:
#     print("You are not eligible for the voting ")

# # nesting
# age = 95
# if(age>=18):
#     if(age >=80):
#         print("cannot drive")
#     else:
#         print("can drive")
# else:
#     print("cannot drive")

# # WAP to check if a number entered by the user is odd or even
# num = int (input("Enter a number "))
# rem = num % 2
# if(rem == 0):
#     print("the number is even")
# else:
#     print("the number is odd")
# WAP to find the greatest of 3 numbers entered by the user
n1 = int(input("Enter a 1st number"))
n2 = int(input("Enter a 2nd number"))
n3 = int(input("Enter the 3rd number"))
if(n1 > n2 and n1>n3):
    print("the greater number is ",n1)
elif(n2>n1 and n2>n3):
    print("the greater number is ",n2)
else:
    print("n3 is greater ")

# WAP to check if a number is a multiple of 7 or not
numm = int(input("Enter a number"))

if(numm %7 == 0):
    print("multiple of 7")
else:
    print("Not multiple of the 7")