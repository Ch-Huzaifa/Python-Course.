class Student: # to initialize a class.
    
    university="Arid" # This is a class attribute that will be same for all objects.
    
    def __init__(self): # This is a constructor and self is an argument which should must passed as it points to the object.
        print("Adding new student!")
    
    @staticmethod #To use a function without self parameter we use this method before. It is used in class level cases.    
    def welcome():
        print("\nWELCOME!")    
        
    def get_info(self,name,aridno): # This is method/Function to perform task in a class. 
            self.name=name
            self.aridno=aridno
            self.age=input("Age:")
            self.marks=input("Marks:") # These are the onject attributes that are different for each instance.
            # Obj Attribute are always written with self.
             
    def show_info(self):
        print("Info :\n",self.name,"\n",self.aridno,"\n",self.age,"\n",self.marks,"\n",self.university)
        
s1=Student()# This is object creation for a class.

s1.welcome()
s1.get_info("Huzaifa","24-Arid-801")
print("\nStudent 1")
s1.show_info()

s2=Student()

s2.welcome()
s2.get_info("Umar","24-Arid-811")  
print("\nStudent 2")    
s2.show_info()