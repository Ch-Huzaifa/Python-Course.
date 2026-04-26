age=int(input("Enter your age to check your driving status:"))
if(age<18 and age>0):
    print("you are underage for driving")
elif(age>=18):
    if(age>=80):#Nested If
        print("You are too Old for driving")  
    else:      
        print("you are eligible for driving")
else:
    print("invalid age")
print("<<<<<<<<<<>>>>>>>>>")
print("")    

age1=int(input("Enter your age to check your voting status:"))
print("you can vote") if age1>=18 else print("you are under age.")
print("<<<<<<<<<<>>>>>>>>>")#This is use of ternary operartor
print("")

print("<<<<<<<<<<>>>>>>>>>")
print("")    

marks=int(input("Enter your Marks:"))
if(marks>=90):
    print("Your grade is A")
elif(90<marks or marks>=80):
    print("Your grade is B")    
elif(80<marks or marks>=70):
    print("Your grade is C")   
elif(70<marks or marks>=60):
    print("Your grade is D")
else:
    print("Your Grade is F")               

print("<<<<<<<<<<>>>>>>>>>")
print("")    
    