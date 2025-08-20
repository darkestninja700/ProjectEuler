#find how many different ways a number can be split into a certain sized number
#e.g 12345 can be selected to 3 giving 123,124,345 etc
import math

total = 0

for i in range(101):
    for j in range(i):
        if math.comb(i,j) > 1000000:
            total += 1
print(total)
