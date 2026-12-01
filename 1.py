inputFile = open('inputs/1', 'r')

inputLines = inputFile.read().split("\n")

inputFile.close()

countArray = []
for i in range(1000):
    countArray.append([i,0])

inputLines = inputLines[:-1]

for line in inputLines:
    countArray[int(line)][1] += 1

countArray.sort(key=lambda x: x[1], reverse=True)

while countArray[-1][1] == 0:
    countArray = countArray[:-1]

result = 1

for i in countArray[:3]:
    result *= i[0]

print("1:")
print(result)

result = 1

for i in countArray[-3:]:
    result *= i[0]

print("2:")
print(result)