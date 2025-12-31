from copy import deepcopy
from collections import defaultdict

with open(r'inputs\day7.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [list(line.rstrip('\n')) for line in raw_input]


def tachyon_manifolder(array, part=1):
    height, width = len(array), len(array[0])
    splits = 0
    tachyons = defaultdict(lambda: 0)
    
    for x in range(width):
        if array[0][x] == "S":
            tachyons[(0, x)] = 1
    
    for _ in range(1, height-1):
        new_tachyons = defaultdict(lambda: 0)
        for tach in tachyons:
            y, x = tach
            amount = tachyons[tach]
            
            if array[y+1][x] == ".":
                if part == 1:
                    new_tachyons[y+1, x] = 1
                else:
                    new_tachyons[y+1, x] += amount
            elif array[y+1][x] == "^":
                if part == 1:
                    new_tachyons[y+1, x-1] = 1
                    new_tachyons[y+1, x+1] = 1
                    splits += 1
                else:
                    new_tachyons[y+1, x-1] += amount
                    new_tachyons[y+1, x+1] += amount
        tachyons = new_tachyons
    
    if part == 1:
        return splits
    else:
        return sum([tachyons[tach] for tach in tachyons])


print(f"Part 1 solution: {tachyon_manifolder(input_strings, 1)}")
print(f"Part 2 solution: {tachyon_manifolder(input_strings, 2)}")