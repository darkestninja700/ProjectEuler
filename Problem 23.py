#sum of numbers that when the factors are added together exceed the value of the
#original number
import itertools
current = []
abundant = []
total = 0
simp = 0
for i in range(1,28123):
    current = []
    for j in range(1,i):
        if i % j == 0:
            current.append(j)
    for x in range(len(current)):
        simp += current[x]
    if simp > i:
        abundant.append(i)
    
total += (list(permutations(abundant, 2)))
print(total)
        
