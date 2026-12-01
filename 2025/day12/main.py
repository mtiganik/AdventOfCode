

shapes = {}
cnt = 0
with open("input.txt") as f:
    lines = [line.rstrip() for line in f if line.strip()]
    i = 0
    while i < len(lines):
        if lines[i].endswith(":") and lines[i][0].isdigit():
            idx = int(lines[i][:-1])
            i += 1
            hashCnt = 0
            while i < len(lines) and all(c in ".#" for c in lines[i]):
                hashCnt += lines[i].count("#")
                i += 1
            shapes[idx] = hashCnt
        elif "x" in lines[i]:
            dims, nums = lines[i].split(":")
            dims = dims.split("x")
            area = int(dims[0]) * int(dims[1])
            nums = list(map(int, nums.split()))
            sumTotal = 0
            for id in range(len(nums)):
                sumTotal += nums[id]*shapes[id]
            print("Area: ", area, " CellSpace: ", sumTotal)
            cnt = cnt +1 if sumTotal < area else cnt
            i += 1
        else:
            i += 1


print(cnt)