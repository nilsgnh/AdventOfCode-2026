def min_instruction_num(barcode):
    for length in range(1, len(barcode) + 1):
        pattern_matched = True
        for i in range(length):
            if len(set(barcode[i::length]) - {"?"}) > 1:
                pattern_matched = False
                break
        if pattern_matched:
            return length
    exit(1)

with open("input.txt", "r") as f:
    codes = [line.strip() for line in f]

# Part 1
res1 = sum(min_instruction_num(barcode) for barcode in codes)
print(f"Part 1: {res1}")


# Part 2
one_code = "".join(codes)
res2 = min_instruction_num(one_code)
print(f"Part 2: {res2}")