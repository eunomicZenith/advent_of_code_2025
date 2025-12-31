with open(r'inputs\day6.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [line.rstrip('\n') for line in raw_input]

lines = [line.split() for line in input_strings]
operators = lines[-1]

part_1_solution = 0

for n in range(len(lines[0])):
    column = [lines[g][n] for g in range(len(lines)-1)]
    operator = operators[n]
    answer = 1 if operator == "*" else 0
    for number in column:
        if operator == "*":
            answer *= int(number)
        else:
            answer += int(number)
    part_1_solution += answer

print(f"Part 1 solution: {part_1_solution}")

# cephalize our input; zip flips it sideways and saves the day
ceph_numbers = ["".join(line) for line in zip(*input_strings)]
# then we get rid of spaces and math symbols
for char in " +*":
    for n in range(len(ceph_numbers)):
        c = ceph_numbers[n]
        c= c.replace(char, "")
        ceph_numbers[n] = c

# prep all the problems
problems = []
prob = []

for line in ceph_numbers:
    if line == "":
        problems.append(prob)
        prob = []
    else:
        prob.append(int(line))
else:
    problems.append(prob)

# now let's solve them and finish off part 2
part_2_solution = 0

for p in range(len(problems)):
    operator = operators[p]
    answer = 1 if operator == "*" else 0
    for number in problems[p]:
        if operator == "*":
            answer *= number
        else:
            answer += number
    part_2_solution += answer

print(f"Part 2 solution: {part_2_solution}")