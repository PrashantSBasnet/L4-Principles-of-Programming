def largestElement(array):
    largest = array[0]

    for n in array:
        if n > largest:
            largest = n

    return largest

testSet = [5,11,7,6,9]
print(largestElement(testSet))

