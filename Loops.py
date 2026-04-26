i=1
while i<=10:
    print("5 x",i,"=",i*5,"\n")
    i+=1
    
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")   





'''element=[1,4,9,16,25,36,49,64,81,100]
i=0
while i<len(element):
    print(element[i],"\n")
    i+=1

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")'''    





'''element=[1,4,9,16,25,36,49,64,81,100]
n=16
i=0
while i<len(element):
    if(element[i]==n):
        print("This Number is at index:",i)
        break 
    i+=1   
if(i==len(element)):
    print("This number does'nt exists.")
    
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")'''    




    
'''element=[1,4,9,16,25,36,49,64,81,100]
i=0
while i<len(element):
    if(element[i]==25):
        i+=1
        continue
    print(element[i])
    i+=1

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")'''





#Moving towards for loop
'''element=[1,4,9,16,25,36,49,64,81,100]
for el in element:
    print(el)       

for val in element:
    if (val==96):
        print("96 found")#IF 36 is found the "for loop" and "else" will be terminated.
        break
else:
    print("Not Found")#Else portion is executed when for loop completes all of its iterations and ussually used when break is used in for loop.

#We can use for loop the same way for tuples and strings to get individual elements.
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")'''





'''for i in range(1,11,2):#range(start,stop,increment).This will start from 1 as "i" and will stop at 11 with an increment of 2. 
    print(i)     #All the odd Numbers will be printed.
    
for el in range(11):#It means start=0 and increment as 1 by default,Stop=10 as 11-1=10 which is compulsory to to pass.
    print(el)  
    
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")'''





#Write a Program that sum the print of first n numbers.
'''n=int(input("Enter the number:"))
sum=0 
for i in range(1,n+1):
    sum+=i
else:
    print("The sum of first ",n,"numbers is: ",sum)           

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")'''




#Write a Program to finf the factorial of first n numbers.
'''n=int(input("Enter the number:"))
fact=1
for i in range(1,n+1):
    fact*=i
else:
    print("The Factorial of first ",n,"numbers is: ",fact)           

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")'''   
    