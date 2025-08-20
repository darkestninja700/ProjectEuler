import math
sums = 5

def primeCheck(x):
    sta = 1
    for i in range(2,int(math.sqrt(x))+1): 
        if(x%i==0):
            sta=0
            return False
        else:
            continue
    if(sta==1):
        return True




        
for i in range(4,2000000):
    if primeCheck(i) == True:
        sums += i
print(sums)
    
    
        
        
    
    
    


    
    

    
        
        
    
