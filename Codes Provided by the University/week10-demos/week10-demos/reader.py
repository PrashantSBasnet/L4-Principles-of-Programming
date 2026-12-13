import sys
print ("Enter filename: ", end="")
fname = input()

try:
    f = open (fname, "r")
    for line in f:
        str = line
        print(line, end="")
    print()
    f.close()
except:
    print("ERROR: ", end="")
    print(sys.exc_info()[1])
