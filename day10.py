from itertools import product, compress
from z3 import Optimize, Int, Sum

with open(r'inputs\day10.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [line.rstrip('\n') for line in raw_input]

# time for parsing
machines = []
for string in input_strings:
    pieces = string.split()
    indicator_goal = [int(ind.replace(".","0").replace("#","1")) for ind in pieces[0][1:-1]]
    joltage_req = [int(_) for _ in pieces[-1][1:-1].split(",")]
    buttons = [[int(toggler) for toggler in butt[1:-1].split(",")] for butt in pieces[1:-1]]
    machines.append([indicator_goal, buttons, joltage_req])

part_1_sol, part_2_sol = 0, 0
for machine in machines:
    indicator_goal, buttons, joltage_req = machine
    record = 1000
    for bin_filter in product((0,1), repeat=len(buttons)):
        sim_indicator = [0 for _ in range(len(indicator_goal))]
        for butt in compress(buttons, bin_filter):
            for switch in butt:
                sim_indicator[switch] = sim_indicator[switch]^1
        if sim_indicator == indicator_goal:
            record = min(record, sum(bin_filter))
    part_1_sol += record
    
    # part 2 is z3 pain
    diosys = Optimize()
    button_variables = [Int(f"b_{i}") for i in range(len(buttons))]
    for but_var in button_variables:
        diosys.add(but_var >= 0)
    for i in range(len(joltage_req)):
        filtered_buttons = [button_variables[indx] for indx in range(len(button_variables)) if i in buttons[indx]]
        jolt_i = joltage_req[i]
        left_side = Sum(filtered_buttons)
        diosys.add(left_side == jolt_i)
    sum_button_vars = Sum(button_variables)
    diosys.minimize(sum_button_vars)
    diosys.check()
    ds_model = diosys.model()
    for var_ans in ds_model:
        part_2_sol += ds_model[var_ans].as_long()

print(f"Part 1 solution: {part_1_sol}")
print(f"Part 2 solution: {part_2_sol}")