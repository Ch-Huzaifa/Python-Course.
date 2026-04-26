marks=[45,50,48,48,39]#This is is list in Python.
print(type(marks),"type of variable marks")
print(marks,"Original list")
print(marks[0],"Index 0 element")
marks[1]=29
print(marks,"Second index is changed")
marks.append(70)
print(marks,"after appending 70")
marks.sort()
print(marks,"after sorting")
marks.reverse()
print(marks,"After reversing")
marks.insert(2,60)
print(marks,"After inserting 60 at index 2")
marks.remove(48)#this will remove 48 but if there are more than one 48 then only the first 48 will be removed.
print(marks,"after removing 48")
marks.pop(5)#it will pop/remove the element at a specific index.
print(marks,"after popping index 5")
print(len(marks),"this is the length of list.")

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")

movie1=input("Enter first movie name:")
movie2=input("Enter second movie name:")
movie3=input("Enter third movie name:")
taste=[movie1,movie2,movie3]
print(type(taste))
print("These are your fav movies:",taste)

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")

list1=[1,2,3,2,1]
copy_list1=list1.copy()
copy_list1.reverse()
if(list1==copy_list1):
    print("This is a Palindrome")
else:
    print("This is not a Palindrome")    

list2=[1,2,3,4,5]
copy_list2=list2.copy()
copy_list2.reverse()
if(list2==copy_list2):
    print("This is a Palindrome")
else:
    print("This is not a Palindrome")  
    
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")

tup=(1,2,3,4,5,2)
print(type(tup))
print(tup)
print(tup[0])
print(tup[1:len(tup)])
print(tup.index(3))#Returns the index of the element in the tuple.
print(tup.count(2))#Count how many times that element appears in the tuple.

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")