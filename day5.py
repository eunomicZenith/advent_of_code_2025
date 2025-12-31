from itertools import combinations

with open(r'inputs\day5.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [line.rstrip('\n') for line in raw_input]

# prepwork: create the lists of fresh ranges and ingredients
fresh_ranges = []
ingredients = []

for line in input_strings:
    if "-" in line:
        fresh_ranges.append([int(_) for _ in line.split("-")])
    elif line != "":
        ingredients.append(int(line))

# let's merge ranges that overlap - this is the brunt of part 2, but doing it here optimizes part 1 a little, so, sure
merged_something = True
while merged_something:
    merged_something = False
    for i_range, n_range in combinations(fresh_ranges, 2):
        i_start, i_end = i_range
        n_start, n_end = n_range
        
        if i_start <= n_start and i_end >= n_end:
            fresh_ranges.remove(n_range)
        elif n_start <= i_start and n_end >= i_end:
            fresh_ranges.remove(i_range)
        elif i_start <= n_start and n_start <= i_end:
            fresh_ranges.remove(i_range)
            fresh_ranges.remove(n_range)
            fresh_ranges.append([i_start, n_end])
        elif n_start <= i_start and i_start <= n_end:
            fresh_ranges.remove(i_range)
            fresh_ranges.remove(n_range)
            fresh_ranges.append([n_start, i_end])
        else:
            continue
        
        merged_something = True
        break

# let's do part 1 and count the fresh ingredients
fresh_count = 0
for ingredient in ingredients:
    for f_range in fresh_ranges:
        range_start, range_end = f_range
        if range_start <= ingredient <= range_end:
            fresh_count += 1
            break

print(f"Part 1 solution: {fresh_count}")

# part 2 is now easy, just sum all the spans of all the fresh ranges
range_span = 0
for f_range in fresh_ranges:
    range_span += f_range[1] - f_range[0] + 1

print(f"Part 2 solution: {range_span}")