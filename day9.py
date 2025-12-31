from itertools import combinations
from shapely import Polygon, contains, prepare

with open(r'inputs\day9.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [line.rstrip('\n') for line in raw_input]

tiles_list = [[int(coord) for coord in line.split(",")] for line in input_strings]
my_floor = Polygon(tiles_list)
prepare(my_floor)

part_1_sol = 0
part_2_sol = 0
for tile_1, tile_2 in combinations(tiles_list, 2):
    x1, y1 = tile_1
    x2, y2 = tile_2
    rect_height = abs(y1-y2) +1
    rect_width = abs(x1-x2) +1
    rect_area = rect_height * rect_width
    part_1_sol = max(part_1_sol, rect_area)
    rect = Polygon([tile_1, [x1, y2], tile_2, [x2, y1]])
    if contains(my_floor, rect):
        part_2_sol = max(part_2_sol, rect_area)

print(f"Part 1 solution: {part_1_sol}")
print(f"Part 2 solution: {part_2_sol}")