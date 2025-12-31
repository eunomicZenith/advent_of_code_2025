with open(r'inputs\day1.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [line.rstrip('\n') for line in raw_input]

dial_num = 50
part_1_sol = 0
part_2_sol = 0

for instr in input_strings:
    # grab the number to add
    added = int(instr[1:])
    
    # rotation sign is negative if going left
    rotsign = -1 if instr[0] == "L" else 1
    
    # move dial
    dial_num += (added * rotsign)
    
    # calculate how many times we're going over zero, for part 2
    if not 0 < dial_num < 100:
        part_2_sol += (dial_num // 100) * rotsign
        # for some reason -250 // 100 is -3, which is weird, but it conveniently takes care of zeroes
    
    # modulo 100 because the dial loops
    dial_num %= 100
    
    # increment part 1 solution if it's zero
    if dial_num == 0:
        part_1_sol += 1

print(f"Part 1 solution: {part_1_sol}")
print(f"Part 2 solution: {part_2_sol}")