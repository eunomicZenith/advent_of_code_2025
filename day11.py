from collections import defaultdict

with open(r'inputs\day11.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [line.rstrip('\n') for line in raw_input]

devices = dict()
for line in input_strings:
    pieces = line.replace(":", "").split()
    devices[pieces[0]] = pieces[1:]

def server_racker(starting_device, final_device,):
    total_finals = 0
    current_paths = {starting_device: 1}
    while list(current_paths.keys()) != [final_device]:
        new_paths = defaultdict(lambda: 0)
        for path in current_paths:
            amount = current_paths[path]
            if path != final_device and path != 'out':
                for output in devices[path]:
                    new_paths[output] += amount
        total_finals += new_paths[final_device]
        current_paths = new_paths
    return total_finals

print(f"Part 1 solution: {server_racker('you', 'out')}")

c_1 = ['svr', 'fft', 'dac', 'out']
c_2 = ['svr', 'dac', 'fft', 'out']
part_2_sol = 0
for c in [c_1, c_2]:
    sa = 1
    for i in range(3):
        sa *= server_racker(c[i], c[i+1])
    part_2_sol += sa
print(f"Part 2 solution: {part_2_sol}")