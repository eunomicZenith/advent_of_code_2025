with open(r'inputs\day2.txt') as input_file:
    raw_input = input_file.read()

ranges = [[int(_) for _ in raw_range.split("-")] for raw_range in raw_input.split(",")]
new_ranges = []

# splitting ranges into two based on digit count if necessary
for my_range in ranges:
    min_r, max_r = my_range
    nd1 = len(str(min_r))
    nd2 = len(str(max_r))
    
    # I checked, there are no ranges that have extremes with a 2-digit difference, so this suffices
    if nd2 - nd1 == 1:
        new_ranges.append((min_r, int("9" * nd1)))
        new_ranges.append((int("1" + ("0" * (nd1))), max_r))
    else:
        new_ranges.append((min_r, max_r))

fake_ids = []
fake_ids_all = []

for my_range in new_ranges:
    min_r, max_r = my_range
    digit_len = len(str(min_r))
    
    # get all the divisors of the digit length
    divisors = []
    for div in range(2,15):
        if digit_len % div == 0:
            divisors.append(div)
    
    for div in divisors:
        
        # grab the first length // div digits
        min_piece = int(str(min_r)[:digit_len // div])
        max_piece = int(str(max_r)[:digit_len // div])
        
        while min_piece <= max_piece:
            
            # repeat that piece div times
            fake_id_attempt = int(str(min_piece) * div)
            
            # check if that potential fake id is within our range
            if min_r <= fake_id_attempt <= max_r:
                if div == 2:
                    fake_ids.append(fake_id_attempt)
                fake_ids_all.append(fake_id_attempt)
            
            min_piece += 1

print(f"Part 1 solution: {sum(fake_ids)}")
print(f"Part 2 solution: {sum(set(fake_ids_all))}") # set avoids duplicates