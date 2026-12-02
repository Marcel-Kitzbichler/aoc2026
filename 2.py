map = "roygbv"
opt_sort = "rvbgyo"
partB = True

inputFile = open('inputs/2', 'r')
inputstring = inputFile.read()
inputFile.close()

#remove \n from the end of the string
inputstring = inputstring[:-1]

if partB:
    #sort all charactes in inputstring by the order of opt_sort
    inputstring = ''.join(sorted(inputstring, key=lambda x: opt_sort.index(x)))

position = 0
distanceTraveled = 0

inputstring = "r" + inputstring

for i in range(0, len(inputstring)-1):
    if position >= len(map) - 14:
        map = map + map
    fromLetter = inputstring[i]
    toLetter = inputstring[i+1]
    possibleMoveTo = []
    for i in range(len(map)):
        if map[i] == toLetter and (i > position):
            possibleMoveTo.append([i, abs(i - position)])
    #sort the possibleMoveTo list by the second element of each sublist (the distance)
    possibleMoveTo.sort(key=lambda x: x[1])
    print(possibleMoveTo)
    position = possibleMoveTo[0][0]
    distanceTraveled += possibleMoveTo[0][1]

print(distanceTraveled)