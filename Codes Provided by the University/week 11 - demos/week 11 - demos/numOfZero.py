def numOfZero(array):
    # initialise zero counter
    zeroCount = 0
    
    n = 0
    while n < len(array):
        if array[n] == 0:
            zeroCount += 1
        n += 1
    
    return zeroCount

print("Starting...")
myList = [0,2,7]
print("Zero count: %i" % numOfZero(myList))

