import math
def pathfinder(gridSize):
    p = math.factorial(gridSize*2) / (math.factorial(gridSize)**2)
    return p
print(pathfinder(20))
    
