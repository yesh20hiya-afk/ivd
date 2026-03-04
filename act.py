x = int (input("Enter a number: ")  )  
f = int (input("enter the number of power: "))
pow_number = 1
for i in range (1, f+1):
    pow_number = x * pow_number
    print (x, "to the power of", i, "is", pow_number)
    
    