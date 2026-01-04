Secret_No=404

atemptts=0
times=99999
    
    #WORKING
while(atemptts<times):
    num=int(input("Guess the Number:"))
    
    if (num != Secret_No):
        atemptts +=1
        print("X Wrong Number!\nTry Again")
    elif (num == Secret_No):
        print("Conguralations U Guess the Right Number\nOOHHRRYY")
        atemptts=times
    else:
        print("Invalid Guess, please enter the number")
        atemptts +=1  
        
    #HINTS    
    if (atemptts == 3):
        print("HINT : there is one 4 in number. ")        
    if (atemptts == 6):
        print("HINT : there is also one 0 in number. ")        
    if (atemptts == 10):
        print("HINT : the number contain 3 digit. ")
    if (atemptts == 11):
        print("HINT : the number is very famous CODE WORD. ")
        
                 
    