from copy import deepcopy

with open(r'inputs\day4.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [list(line.rstrip('\n')) for line in raw_input]

width = len(input_strings[0])
height = len(input_strings)

def paper_forklifter(map, part=1):
    removed_paper = True
    reachable_rolls = 0
    
    while removed_paper:
        removed_paper = False
        new_map = deepcopy(map)

        for y in range(height):
            for x in range(width):
                if map[y][x] == "@":
                    paper_neighbors = 0

                    # look in all direction for paper rolls
                    for y_dir in (-1, 0, +1):
                        for x_dir in (-1, 0, +1):
                            if not (y_dir == 0 and x_dir == 0):
                                new_x = x + x_dir
                                new_y = y + y_dir
                                if 0 <= new_y < height and 0 <= new_x < width:
                                    if map[new_y][new_x] == "@":
                                        paper_neighbors += 1

                    if paper_neighbors < 4:
                        reachable_rolls += 1
                        new_map[y][x] = "X"
                        removed_paper = True
        if part == 1:
            return reachable_rolls
        map = new_map
    
    return reachable_rolls


print(f"Part 1 solution: {paper_forklifter(input_strings)}")
print(f"Part 2 solution: {paper_forklifter(input_strings, 2)}")