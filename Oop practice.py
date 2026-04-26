'''Write a program in which there is a class circle having three methods area() to calculate area ,
perimeter() to calculate perimeter and show() to show the results.'''

class Circle:
    def __init__(self,radius):
        self.radius=radius
        
    def area(self):
        pie=3.14
        self.a=pie*(self.radius**2) #Area=πr^2
        
    def perimeter(self):
        pie=3.14
        self.pr=2*pie*self.radius #C=2πr
        
    def show(self):
        print("Area =",self.a,"\nPerimeter =",self.pr)
                
ch="y"
while ch!="n":
    radius=int(input("Enter the Radius:"))
    c1=Circle(radius)
    c1.area()
    c1.perimeter()
    c1.show()
    ch=input("\nDo you want to continue(y/n):")
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("") 






'''Write a program that has a class Employee with role,department and salary as attributes and 
showdetails as method and also had a child class as Engineer which has 2 additional attributes
as name and age.'''
'''
class Employee:
     
     def __init__(self,role,department,salary):
          self.role=role
          self.department=department
          self.salary=salary
          
     def showdetails(self):
         print("Role =",self.role,"\nDepartment=",self.department,"\nSalary =",self.salary)
         
class Engineer(Employee):
    def __init__(self,name,age,role,department,salary):
         super().__init__(role,department,salary)
         self.name=name
         self.age=age
         
    def show(self):
        print("Name =",self.name,"\nAge=",self.age)
        super().showdetails()
        
e1=Engineer("Huzaifa",20,"HOD","UIIT",200000)
e1.show() 
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")       
'''   





'''Write a program that will have a class Order with two attributes as item name and item price.
and by using __gt__ make it possible: at writing (obj1>obj2) the system should return if 
true and vicecersa'''
'''
class Order:
    def __init__(self,item,price):
          self.item=item
          self.price=price
    
    def __gt__(self,o2):
        if(self.price>o2.price):
            return True
        else:
            return False
        
o1=Order("Lays",80)
o2=Order("Cheetos",130)
print(o1>o2)              
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")          
             
'''