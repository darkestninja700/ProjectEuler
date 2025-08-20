from num2words import num2words
 
total = 0
current = ""
for i in range(1,1001):
    current = num2words(i)
    for j in range(len(current)):
        if current[j] != " " and current[j] != "-" :
            total += 1
print(total)    

