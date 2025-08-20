#Pentagonal numbers follow n(3n-1)/2 22 + 70 = 92 all numbers are pentagonal
#althrough 70-22 = 48 48 is not pentagonal
#find the pair of pentagonal numbers that have sum and difference as pentagonal
pentagonals = []

def pentagonaladd(num):
    pentagonals.append(num*(3*num-1)//2)    
pair = []
    
def summable(n, l):
    for v in l:
        pentagonals_no_v = pentagonals[:]
        pentagonals_no_v.remove(v)
        if n - v in pentagonals_no_v:
            pair.append(i)
            pair.append(v)
            return True
    return False 

for i in range(1000000):
    pentagonaladd(i)

while True:
    if summable == True:
        print(pair)
print(pair)        
    
