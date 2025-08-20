fart = 0
fact = 1
for i in range(1,101):
    fact = fact * i
strat = str(fact)
for i in range(len(strat)):
    fart += int(strat[i])
print(fart)
