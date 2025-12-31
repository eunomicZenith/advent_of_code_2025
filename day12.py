with open(r'inputs\day12.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [line.rstrip('\n') for line in raw_input]

presents_sizes = dict()
presents = []
trees = []
current_present = []

for line in input_strings:
    if "#" in line:
        current_present.append(line)
    if len(line) == 0 and len(current_present) != 0:
        presents_sizes[tuple(current_present)] = str(current_present).count('#')
        presents.append(tuple(current_present))
        current_present = []
    if "x" in line:
        pieces = [int(p) for p in line.replace(":", "").replace("x", " ").split()]
        tree = [pieces[0:2], pieces[2:]]
        trees.append(tree)


def wish_sizer(wl):
    size = 0
    for i, quant in enumerate(wl):
        size += presents_sizes[presents[i]] * quant
    return size


sol = 0
for tree in trees:
    width, height = tree[0]
    spacious_presents_capacity = (width // 3) * (height // 3)
    wishlist = tree[1]
    if wish_sizer(wishlist) > width * height:
        continue
    if sum(wishlist) <= spacious_presents_capacity:
        sol += 1

print(f"Solution: {sol}")