from itertools import combinations
from math import sqrt
from copy import deepcopy

with open(r'inputs\day8.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [line.rstrip('\n') for line in raw_input]

junctions = [tuple([int(n) for n in j.split(",")]) for j in input_strings]

all_distances = dict()
for jun_1, jun_2 in combinations(junctions, 2):
    x1, y1, z1 = jun_1
    x2, y2, z2 = jun_2
    distance = sqrt(((x2 - x1)**2) + ((y2 - y1)**2) + ((z2 - z1)**2))
    all_distances[frozenset((jun_1, jun_2))] = distance

listed_distances = [[all_distances[pair], pair] for pair in all_distances]
sorted_distances = sorted(listed_distances, key=lambda pair: pair[0])


def junction_joiner(s_distances, part=1):
    unjoined_junctions = deepcopy(junctions)
    circuits_to_do = 1000 if len(input_strings) > 100 else 10
    groups = []
    for entry in s_distances:
        circuits_to_do -= 1
        pair = list(entry[1])
        groups_found = [None, None]
        
        # finding any groups that already have these two junctions
        for jun_number in (0,1):
            jun = pair[jun_number]
            
            # marking the junctions as dealt with
            if jun in unjoined_junctions:
                unjoined_junctions.remove(jun)
            
            for group in groups:
                if jun in group:
                    groups_found[jun_number] = group
        
        gf_0, gf_1 = groups_found
        # if they're the same, and they're both None, that means this is a new group, so we add it
        # (if they weren't both None, that means they're already in the same group, so do nothing)
        if gf_0 == gf_1:
            if gf_0 is None:
                groups.append(set(pair))
        # if only one element is already in a group, add the other element to that group
        elif gf_0 is None:
            groups.remove(gf_1)
            gf_1.add(pair[0])
            groups.append(gf_1)
        elif gf_1 is None:
            groups.remove(gf_0)
            gf_0.add(pair[1])
            groups.append(gf_0)
        # if we've found two groups the elements are a part of, and neither is None, then we need to merge their groups
        else:
            groups.remove(gf_0)
            groups.remove(gf_1)
            groups.append(gf_0.union(gf_1))
        
        if part == 1 and circuits_to_do <= 0:
            group_sizes = sorted([len(group) for group in groups], reverse=True)
            part_1_sol = 1
            for size in group_sizes[:3]:
                part_1_sol *= size
            return part_1_sol
        
        # part 2 ends when we have no unjoined junctions AND WE HAVE A SINGLE BIG GROUP, otherwise we might have multiple
        if part == 2 and len(unjoined_junctions) == 0 and len(groups) == 1:
            jun_1, jun_2 = pair
            x_jun_1, x_jun_2 = jun_1[0], jun_2[0]
            return x_jun_1 * x_jun_2


print(f"Part 1 solution: {junction_joiner(sorted_distances, 1)}")
print(f"Part 2 solution: {junction_joiner(sorted_distances, 2)}")