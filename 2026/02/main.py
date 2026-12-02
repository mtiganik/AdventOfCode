
#Copy your program code here
program = "your groovyyoyo here"

p1Path,p1Curr, p1Dist, p2Path, p2dist  = "roygbv", "r", 0, "rvbgyo", -5

def lenBtw(curr, next):
    if curr == next:
        return 6
    currS = p1Path.rfind(curr)
    nextS = p1Path.rfind(next)
    if currS < nextS:
        return nextS - currS
    else:
        return len(p1Path) - (currS - nextS)

for ch in program:
    p1Dist += lenBtw(p1Curr,ch)
    p1Curr = ch

for ch in p2Path:
    numChars = program.count(ch)
    p2dist = p2dist + 6*numChars

print("Part 1: ", p1Dist)
print("Part 2: ", p2dist)
