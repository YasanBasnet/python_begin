marks = [94,98,84,45.5,45,45]
print(marks)
print(type(marks))
print(marks[0])
print(len(marks))
student =["Yasan",98,22,"Python"]
print(student)
student[0] = "krishna" 
print(student[0])

# list slicing
marks = [1,2,3,4,5,5]
print(marks[1:2])



# list methods
list = [2,1,3]
list.append(21)
list.sort()
print(list)
list.sort(reverse=True)
print(list)
list.reverse()
print(list)
list.insert(0,5)
print(list)

list = [2,1,3,1]
list.remove(1)
list.pop(0)
print(list)

# Tuples in Python
tup = (87,64,33,95,76)
print(type(tup))
print(tup[0])
tuple = ()
print(tuple)

# Tuple Methods
tup = (2,1,3,2)
print(tup.index(1))
print(tup.count(2))

# WAP to ask the user to enter names of their 3 favorite movies and store them in list
movies = []
mov1 = input("Enter the first movie: ")
mov2 = input("Enter the second movie: ")
mov3 = input("Enter the third movie: ")
movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)

# WAP to check if a list contains a palindrome of the elements .
list1 = [1,2,1]
list2 = [1,2,3]
copy_list1 = list1.copy()
copy_list1.reverse()
if(copy_list1 == list1):
    print("palindrome")
else:
    print("not palindrome")


# WAP to count the number of the students with the "A" grade in the following tuple
tup =("C","D","D","A")
print(tup.count("A"))