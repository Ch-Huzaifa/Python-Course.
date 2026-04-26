with open("practice.txt","w") as f:    #This is an another method to initialize an object.
    f.write("Hi everyone \nwe are learning File I/O \nusing Java.\nI like programming in Java.")



'''with open("practice.txt","r") as f:
    data=f.read()
    print(data)'''
 
 
    
'''new_data=data.replace("Java","python")    #Replacing the word Java with Python using string function replace.
print ("\n\n......After Replacing:......\n\n")

with open("practice.txt","w") as f:
    f.write(new_data)
    print(new_data)'''


    
'''word="learning" #Finding if word learning exists or not?
if(data.find(word) != -1):
    print("Found In the file data.")
else:
    print("not found")'''  


'''def check_for_word_at_line(): #Finding if word learning exists or not and which line?
    word="like"
    data=True
    line=1
    with open("practice.txt","r") as f:
        while data:   #Data will become false when there is no line further to read.
            data=f.readline()
            if(data.find(word) != -1):
                print("Found at line ",line)   
            line+=1     
        
check_for_word_at_line()'''          
        