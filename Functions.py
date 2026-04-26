def cal_sum(a,b):#We can also define parameters as(a=1,b=2) instead of passing.
    return a+b

ch="y"
while ch!="n":
    x=int(input("1st number:"))
    y=int(input("2nd number:"))
    sum=cal_sum(x,y)
    print(sum)
    ch=input("Do you want to continue(y/n):")
  
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")



  
'''def cal_fact(n):
    fact=1
    for i in range(1,n+1,1):
        fact*=i
    return fact

n=int(input("Enter the number:"))
f=cal_fact(n)
print("The Factorial of",n,"is =",f)        

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")'''



'''def show(n):#It is a Recursive function.
    if(n==0):
        return
    else:
        print(n,end=" ")# end=" " will print the elements on a single line .
        show(n-1)
    
show(5) 

print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")'''



'''def calfact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*calfact(n-1)
        
f=calfact(5)
print(f)        
   
print("<<<<<<<<<<<<<<<>>>>>>>>>>>>")
print("")'''   