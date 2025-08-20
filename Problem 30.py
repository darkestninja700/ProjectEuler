total = 0
cursum = 0
current = ""
for i in range(2,1000000):
    current = str(i)
    cursum = 0
    for j in range(len(current)):
        cursum += int(current[j]) ** 5
    if cursum == i:
        total += i
        
print(total)        
    
