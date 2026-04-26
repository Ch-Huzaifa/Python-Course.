str1="My name is Huzaifa."
str2="I am 19 years old."
str3="I live in Rawalpindi."
print(str1+str2+str3+"thanks")#String Concatenation.
print(len(str1))
print(len(str2))
print(len(str3))
print(str2[:4])#from 0-3 bcz last ending index valuue is not printed.It's called slicing in python.
print(str2[3])
print(str2[5:])#from 5-last index, you can also write 5:len(str2).

str="my Name is Huzaifa. I live in Rawalpindi.I am 19 years old."
print(str.endswith("old."))#returns true if ends with the text in ""
print(str.capitalize())#olny use when you have a single word as string bcz it make all the other letters small.
print(str.replace("Huzaifa","Ali"))#replaces the old text with the new text.
print(str.count("i"))#count how many times the element appears.
print(str.find("H"))#returns the first index of occurence.