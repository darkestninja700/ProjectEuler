#find sum of all numbers that are palindromes in both denary and binary with
#representing the same number e.g 5 == 101
total = 0
binary = ""
current = ""
def dec_to_bin(x):
    return bin(x)[2:]

for i in range(1000001):
    current = str(i)
    if current == current[::-1]:
        binary = dec_to_bin(i)
        if binary == binary[::-1]:
            total += i

print(total)
            
    
