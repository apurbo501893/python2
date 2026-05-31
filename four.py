# dictionary in python

# student = {
#     "name": "apurbo",
#     "cgpa": 9.6,
#     "Marks": [99, 98, 97],
#     "age" : 22,
#     "subject" : ["python","c","C++"]
# }

# print(student)
# print(type(student))

#null dict

# info = {

# }
# info["name"] = "apurbo"
# print(info)

#nested dictionaries

# student = {
#     "name" : "Apurbo",
#     "subject" : {
#         "phy" : 97,
#         "chy" : 98,
#         "math" : 95
#     }
# }
# print(student)
# print(student["subject"])

# print(list(student.keys()))#key methods
# print(student.items())#items methods
# print(list(student.items()))

# pairs = list(student.items())
# print(pairs[0])

# print(student.get("name"))#get methods

# new_dict = {"city":"delhi","age":16}
# student.update(new_dict)

# print(student)

#set
# collection = {1,2,3,4,"hello","world"}
# print(collection)
# print(type(collection))
# print(len(collection))

# # pop,remove,clear,
# info = set()
# info.add(1)
# info.add(2)
# info.add(3)
# info.add("apurb")
# info.add((1,2,3))

# col = {"hello","apurbo","world","coding"}
# print(col.pop())
# print(col.pop())


# set1 = {1,2,4}
# set2 = {2,3,4}

# print(set1.union(set2))
# print(set1)
# print(set2)

#prectices_Question

# dic = {
#     "cat":"a smalll pets",
#     "table":["a piece of furniture","list of facts & figure"]
# }
# print(dic)

# subjects = {
#     "python","java","c++","javascipt","java",
#     "python","java","c++","c"
# }

# marks = {}

# x = int(input("Enter phy: "))
# marks.update({"phy": x})

# x = int(input("Enter math: "))
# marks.update({"math": x})

# x = int(input("Enter chem: "))
# marks.update({"chem": x})

# print(marks)

values = {9,9,25,8,8,0}
print(values)