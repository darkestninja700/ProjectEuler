#How many distinct terms are generated between 2**100 and 100**100
distinct = []
for i in range(2,101):
    for j in range(2,101):
        if i ** j not in distinct:
            distinct.append(i**j)
print(len(distinct))
        
        
