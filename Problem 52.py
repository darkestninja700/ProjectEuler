#Find the smallest number x that has all its digits the same for 2x 3x 4x 5x
#and 6x
number = 0
found = False
current = ""
numbers = []
next1 = 0
while found == False:
    number += 1
    numbers = []
    current = str(number)
    number = [x for x in current]
    for i in range(6):
        next1 = number * i
        current = str(next1)
        for j in range(len(current)):
            if current[j] in numbers:
                pass
            else:
                break
    found = False
print(number)
