
from z3 import *
import itertools

def ParseInput(filename):
    with open(filename) as f:
        lines = [line.rstrip() for line in f if line.strip()]
    
    shapes = {}
    regions = []

    i=0
    while i < len(lines):
        if lines[i].endswith(":") and lines[i][0].isdigit():
            idx = int(lines[i][:-1])
            i += 1
            grid = []
            while i < len(lines) and all(c in ".#" for c in lines[i]):
                grid.append(lines[i])
                i += 1
                shapes[idx] = grid
        elif "x" in lines[i]:
            size, nums = lines[i].split(":")
            w,h = map(int, size.split("x"))
            nums = list(map(int, nums.split()))
            counts = {shape: nums.count(shape) for shape in set(nums)}
            regions.append((w,h, counts))
            i += 1
        else:
            i += 1
    
    return shapes, regions

def rotate(grid):
    return ["".join(row[i] for row in reversed(grid)) for i in range(len(grid[0]))]

def flip(grid):
    return [row[::-1] for row in grid]

def allVariants(grid):
    seen = set()
    variants = []
    g = grid
    for _ in range(4):
        g = rotate(g)
        for f in (g, flip(g)):
            tup = tuple(f)
            if tup not in seen:
                seen.add(tup)
                variants.append(f)
    return variants

def fitsRegion(width, height, shapes_var_counts):
    s = Solver()

    placements = []  # list of (x, y, variant, shapeIdx)

    for shape_idx, count in shapes_var_counts.items():
        # All rotated/flipped versions of this shape
        variants = allVariants(shapes[shape_idx])

        for inst in range(count):
            # Create Z3 integer variables for placement
            var_x = Int(f"x_{shape_idx}_{inst}")
            var_y = Int(f"y_{shape_idx}_{inst}")
            var_rot = Int(f"rot_{shape_idx}_{inst}")  # index into variants list

            s.add(var_x >= 0, var_y >= 0)
            s.add(var_rot >= 0, var_rot < len(variants))

            placements.append((shape_idx, inst, var_x, var_y, var_rot, variants))

            # Boundaries: depending on rotation
            for ridx, v in enumerate(variants):
                h = len(v)
                w = len(v[0])
                s.add(Implies(var_rot == ridx, var_x + w <= width))
                s.add(Implies(var_rot == ridx, var_y + h <= height))

    # ---------- Overlap constraints ----------
    # For every pair of shape instances, ensure they do not overlap on '#' cells
    for (shapeA, instA, xA, yA, rA, varsA), (shapeB, instB, xB, yB, rB, varsB) in itertools.combinations(placements, 2):

        for rAidx, gridA in enumerate(varsA):
            for rBidx, gridB in enumerate(varsB):

                # list of coordinates of # for each variant
                Acoords = [(ax, ay) for ay, row in enumerate(gridA) for ax, c in enumerate(row) if c == "#"]
                Bcoords = [(bx, by) for by, row in enumerate(gridB) for bx, c in enumerate(row) if c == "#"]

                for (ax, ay) in Acoords:
                    for (bx, by) in Bcoords:
                        # If both shapes cover same global cell => conflict
                        conflict = And(
                            rA == rAidx,
                            rB == rBidx,
                            xA + ax == xB + bx,
                            yA + ay == yB + by
                        )
                        s.add(Not(conflict))

    return s.check() == sat


shapes, regions = ParseInput("input.txt")

for idx, (w,h,counts) in enumerate(regions):
    ok = fitsRegion(w,h,counts)
    print(ok)

print("hello")