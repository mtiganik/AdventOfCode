
arr = []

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

el1 = arr[0]
el2 = arr[1]
el3 = arr[2]

p1 = el1[1]*el2[1]*el3[1]

arr.sort(reverse=False)
el1 = arr[0]
el2 = arr[1]
el3 = arr[2]
p2 = el1[1]*el2[1]*el3[1]
print("Part 1: " , p1)
print("Part 2: " , p2)