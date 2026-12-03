
grid=[]
for x in open("input.txt"):
    elemens = list(x.rstrip())
    grid.append(elemens)

#Add additional elements to right of grid
width = len(grid[0])
for x in grid:
    for j in range(width):
        x.append(".")

#additional elemens to bottom of grid
length = len(grid)
for x in range(length):
    newEl = ["."]*2*width
    grid.append(newEl)

numSqrs = 0

def checkIfSquare(i, j,w):
    if grid[i+w][j]=="#" and grid[i+w][j+w] == "#":
        return True
    else: return False

# def checkIfSquare(i,di,j,dj):
#     if 

for i,row in enumerate(grid):
    for j,col in enumerate(row): 
        if col == "#":
            dj = j
            di = i
            while True:
                if grid[i+di][j+dj] == "#":
                    if checkIfSquare(i,di,j,dj):
                        numSqrs += 1

                dj +=1
                if dj > width:
                    di +=1
                    dj = 0
                    continue
                if di > length:
                    break
                
            # for checker in range(1, width):
            #     if grid[i][j+checker] == "#":
            #         if checkIfSquare(i, j, checker):
            #             numSqrs += 1

print("Part 1: ", numSqrs)