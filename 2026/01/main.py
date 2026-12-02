arr, p1, p2 = [],1,1

def isIntInArr(val):
    for el in arr:
        if el[1] == val:
            el[0] = el[0] +1
            return True
    return False

for x in open("input.txt"):
    item = int(x)
    if not isIntInArr(item):
        valToAdd = [1,item]
        arr.append(valToAdd)

arr.sort(reverse=True)

for i in range(0,3):
    p1 *= arr[i][1]
    p2 *= arr[-i-1][1]

print("Part1:" ,p1)
print("Part2:" ,p2)