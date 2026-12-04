import re

p1 = 0

def checkForSet1(inp):
    c = inp[0]
    for x in inp:
        

def GetCount(inp):

    if checkForSet1(inp):
        return 1


    # only questionmarks
    if re.fullmatch(r"[?]+", inp):
        return 1
    #only one letter in sequence
    chars = len(set(inp) & set("roygbv"))
    if chars == 1:
        return 1
    print(inp)
    return 0


for x in open("input.txt"):
    p1 += GetCount(x.rstrip())

print(p1)