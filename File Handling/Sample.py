f=open("sample.txt","w") 
f.write("My name is Huzaifa.\nI am 19 years old.\nI live in Rawalpindi")
f.write("\nI am BSCS Student")
f.close()

'''
fw=open("sample.txt","w").... This is the method to create and open a file.
where:
 
1) "f" is the object to handle file operations and it can be any variable name.
2) "sample.txt" is the file name with its extension. 
3) "w" means that you have opened the file in write mode so you can only write before closing the file.
4) f.write is used to write inside the file.
5) after performing the opeartions you havr to close the file.

'''


fa=open("sample.txt","a")
fa.write("\nThank you!")
fa.close()


'''

once you have closed the file then you have to open the file in append(a) mode
so you can add the new data at the end of the existing data in file otherwise the previous
data will be overwrited wuth the new one.

'''


fr=open("sample.txt","r")
line=fr.read(5)
print(line)
fr.close()


'''

1) In order to read the data or to show data on output screen you have to open the file in
read(r) mode and use the function obj.read() to read the data store the data into some variable
and print the way you want.
2) obj.readline() raeds the data of one line and increments to the next line the number of times you 
will use the function in your code.
3) obj.raed(n) will read the first n characters of the data.
  
'''

'''In order to delete a file we use a Module called "OS" so we have to write:

import os
os.renove(filename)

this will delete the file.

'''