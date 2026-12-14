dict = {
    "name" : "Yasan",
    "CGPA" : 3.67,
    "age" : 22,
    "SUbjects" : ["maths","science","GK"],
    "is_adult" : True,
    12.99 : 23.22

}
print(dict)
print(type(dict))
print(dict["name"])
dict["name"] = "Krishna"
print(dict)


# Null Dictionary
null_dict = { }
null_dict["name"] = "Everest"
print(null_dict)

# Nested Dictionary
student ={
    "name" : "yasan",
    "subjects" : {
        "physics" : 67,
        "chemistry" : 34
    }
}
print(student)

print(student.keys())
print(student.values())
print(student.items())
print(len(student))
print(student.get("name"))
print(list(student.keys()))
student.update({"C-Programming" : 98 })
print(student)

# Set in python
collection = {1,2,3,4,"hello","world",4}   #duplicate item ignore in set
print(collection)
print(type(collection))

collection1 = { }#empty dictionary so
collection2 = set()#empty set
print(collection1)
print(collection2)

collection = set()
collection.add(1)
collection.add(2)
print(collection)

collection.remove(1)
print(collection)
collection.clear()
print(collection)
collection.add(8)
print(collection)

set1 = {1,2,3}
set2 = {2,3,4}
print(set1.union(set2))
print(set1.intersection(set2))

# Practice Question
dictionary = {
    "cat" : "a small animal",
    "table" : ["a piece of furniture","list of facts and figures"]
}
print(dictionary)



