class Account:
    def __init__(self, acc_no, acc_pass):
        self.acc_no=acc_no
        self.__acc_pass=acc_pass #This "__" with acc_pass will make it private and we can't access it outside the class.
    
    def __hello(self): # Making a method private.
        print("Hello User!")
        
    def welcome(self):
        self.__hello()    
        
a1=Account("123","abc")
a1.welcome() #You can't call hello() method directly so using welcome() method to call it.       
print(a1.acc_no) # we can olny call acc.name bcz pass is a private attribute. 

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")   





'''

class Car:
    def __init__(self):
        self.clutch=False
        self.accelerator=False
        self.brake=False
        
    def start(self):
        self.clutch=True
        self.accelerator=True
        self.brake=False
        print("\nCar is started")
            
    def stop(self):
        self.clutch=False
        self.accelerator=False
        self.brake=True
        print("\nCar is stopped")
        
            
        
c1=Car()

ch="y"
print("\n<<<<<<<<<<  Drive now   >>>>>>>>>>>>")
while ch!="n":
    print("\n To start press 1 and to stop press 2")
    i=input("\nChoice:")
    if(i=="1"):
        c1.start()
    elif(i=="2"):
        c1.stop()
    else:
        print("invalid choice")
    ch=input("\nDo you want to continue your ride (y/n):") 
print("\n\n<<<<<<<<< You are a good rider.....thanks for experiencing!  >>>>>>>>>>") 

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")   

'''   





'''
#Understanding the process of Inheritance.                               
class Car:
    color="black"
    size="large"
    company="HZ Cars"
    
    @staticmethod
    def start():
        print("\nCar is Started!")
        
    @staticmethod
    def stop():
        print("\nCar is Stopped!")
        
class Toyota(Car): # Inheriting Class "Car" in Class "Toyota" to use its methods and attributes.
    def __init__(self, brand, price):        
        self.brand=brand
        self.price=price
        
    def showinfo(self):
        print("\n<<<<<<<<<<<  Car Info  >>>>>>>>>>>\n", self.brand,"\n" , self.price  , "\n" , self.color , "\n" ,self.size , "\n" , self.company) # Using parent class attributes.    
        
c1=Toyota("Toyota",5000000)

c1.showinfo()
c1.start()  #using parent class functions with child class object.
c1.stop()        

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")   
                
'''    





'''
class Car:
    def __init__(self,type):
        self.type=type
        
    @staticmethod
    def start(): 
        print("Car is started.")   
        
class Toyota(Car):
    def __init__(self, name ,type):
        super().__init__(type) # Here super() is pointing to the parent class and thats how we can point to parent class functions.
        self.name=name
        super().start() # Using the parent class function in child class.
        
'' Whenever we had to point to any of base class function to pass an argument to use it its
functionality we use super function to point to the parent class. ''        
        
c1=Toyota("Civic","Toyota")  
print(c1.name)
print(c1.type)      
                
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("") 

''' 





'''
class Person:
    
    name="John"
    
    def changename(self,name):
        self.name=name # This will create a new variable "name" and will not assign to class attribute name. 
        
pp1=Person()
pp1.changename("Huzaifa")
print("\nWithout using (@classmethod)\n")
print("p1.name :",pp1.name) #This will give Huzaifa.
print("Person.name :",Person.name)  #This will give John.


print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")
'''





'''In order to assign name value to class attribute we have to write a function with(method class) 
with first argument as (cls,) which points to the class .

#After using @classmethod what will happen  

class Persons:
    name="John"
    
    @classmethod
    def changenames(cls,name):
        cls.name=name
        
p1=Persons()
p1.changenames("Huzaifa")
print("\nWith using (@classmethod)\n")
print("p1.name :",p1.name) #This will give Huzaifa.
print("Persons.name :",Persons.name)  #This will also give Huzaifa        
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")        
'''





''' By using "Property decorator" with some function,it will return the value of that function 
to the variable, named as function name and stored the return value as its own value which you 
can use later ... Property is used when there is chance of mauplating the data .
like if we change the "phy" marks it will just change the phy marks but the percentage of student
will remain same ...but if we property it will automatically perform this task when ever we call
that attriibute with the object it will take the updated values of each subject and returns the 
updated percentage. '''

'''
class Student:
     def __init__(self,name,phy,comp,math):
         self.name=name
         self.phy=phy
         self.comp=comp
         self.math=math
         
     @property
     def percentage(self):
         return str((self.phy+self.comp+self.math)/3)+"%"
        


s1=Student("Huzaifa",86,98,90)
print("when phy marks were 86 the percentage is:",s1.percentage)
s1.phy=95  
print("when phy marks are 95 the percentage is:",s1.percentage)       
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")  
''' 





'''
#Understanding the concept of POLYPHORMISM.
class Complex:
    
    def __init__(self,real,img):
        self.real=real
        self.img=img
        
    def shownumber(self):
        print(self.real,"i +",self.img,"j")
        
    def __add__(self,c2): # __add__ is dunder function for "+" which will perform the same work as c3=c1.add(c2) will perform.
        new_real=self.real+c2.real
        new_img=self.img+c2.img
        return Complex(new_real,new_img)
            
        
c1=Complex(1,3)         
c1.shownumber()
c2=Complex(4,6)         
c2.shownumber()
c3=c1+c2
c3.shownumber()
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")   
'''                                                        