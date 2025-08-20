#below one million how many numbers can be rearranged to be prime in all
#combinations
import math
counter = 13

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

def rotations(num):
    rotated = []
    m = str(num)
    for _ in m:
        rotated.append(int(m))
        m = m[1:] + m[0]
    return rotated


def prime_count(limit):
    counter = 13 
    for number in range(100, limit + 1):
        if all(primeCheck(rotation) for rotation in rotations(number)): 
            counter += 1
    print(counter)
    return counter
    
prime_count(1000000)
