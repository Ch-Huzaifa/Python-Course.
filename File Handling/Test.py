with open("test.txt","w") as f:
    f.write("1,2,3,4,5,6,7,8,9,10")


# Splitting the numbers from the data string and checking how many even numbers are there by changing there datatype.
# Method 1:     
'''with open("test.txt","r") as f: 
    data=f.read()
    num=""
    count=0
    for i in range(len(data)):
        if(data[i] != ","):
            num+=data[i]
        else:
            n=int(num)
            if(n%2 ==0):
                count+=1
            num=""    
    print("Even numbers:",count)
        '''


# Method 2:

        
'''with open("test.txt","r") as f:
    data=f.read()
    new=data.split(",")  #It will the split the data string into a list of substrings.
    print(type(new)) #Now nwe is a list of substrings. 
    print(new)
    count=0
    for i in new:
        if(int(i)%2==0):
            count+=1
    print("Even numbers:",count)'''    