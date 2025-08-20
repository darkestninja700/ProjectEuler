numbers =[1,2,3,4,5,6,7,8,9]
permutations = 0
versions = []
while permutations < 1000000:
    if numbers not in versions:
        numbers.shift(1)
        permutations += 1
    
    
