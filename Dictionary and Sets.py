student={
    "name":"Huzaifa",
    "age":19 ,
    "cgpa":3.67,
    "semester":4,
    "courses":["ML","WT","LA","SS","IS","EW"],#If a key has more than one value use lists,touples. 
}
student["name"]="Huzaifa Aamir"
student["Arid_no"]="24-Arid-801"
student.update({"University":"Arid"})#both methods are valid to update the Dictionary and can add multiple values and keys here in single line using {key:value,key:value}
print(type(student))
print(student.keys())#Returns the List of keys only.
print(student.values())#Returns the List of vales only.
print(student.get("name"))
print(student)

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")

semester={
    "name":"Huzaifa",
    "semester":4,
    "courses":{#Nested Dictionary
        "ML":48,
        "WT":45,
        "LA":48,
        "SS":28,
        "IS":30,
        "EW":48
        },
}
print(type(semester))
print(semester["courses"]["ML"])#This is used to access nested key value.
print(semester)

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")

#Now Discussing the Sets.
collection={1,2,3,4,5,"Ali","Umar","Ahmad",5,6.67,"Ali",9.25,6.76}#Duplicate values are considered only once..
print(type(collection))
collection.add(6)#to add a value.
collection.remove("Ahmad")#remove the given Element.
print(collection.pop())#returns any random value from the set.
print(len(collection))
print(collection)
emp_set=set()#it is used to create an empty set.
collection.clear()#it is used to clear the elements of the set.

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")

set1={1,2,3}
set2={3,4,5}
union_set=set1.union(set2)
intersection_set=set1.intersection(set2)
print(set1,"This is set1")
print(set2,"This is set2")
print(union_set,"This is Union set")
print(intersection_set,"This is Intersection set")

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")