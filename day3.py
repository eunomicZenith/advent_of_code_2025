with open(r'inputs\day3.txt') as input_file:
    raw_input = input_file.readlines()
input_strings = [line.rstrip('\n') for line in raw_input]


def recursive_joltaginator(bank, needed_digits):
    for arab_digit in "9876543210":
        if arab_digit in bank:
            digit_pos = bank.index(arab_digit)
            
            # if this is the last digit we need, stop recursing
            if needed_digits == 1:
                return arab_digit
            
            # if, picking that arab_digit, there's less space left than we need digits, then this is not it
            if len(bank) - digit_pos < needed_digits:
                continue
            else:
                # we've found something that might work, check deeper
                trimmed_bank = bank[digit_pos+1:]
                answer = recursive_joltaginator(trimmed_bank, needed_digits-1)
                if answer is not False:
                    return arab_digit + answer
                else:
                    return False
    return False


print(f"Part 1 solution: {sum([int(recursive_joltaginator(line, 2)) for line in input_strings])}")
print(f"Part 2 solution: {sum([int(recursive_joltaginator(line, 12)) for line in input_strings])}")
