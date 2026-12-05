def do_op(operation, val):
    op = operation[1:-1]
    if len(op) == 1:
        return int(str(val) + str(op))
    elif op[0] == "*":
        return val * int(op[1])
    elif op[0] == "/":
        return val // int(op[1])
    elif op == "oct":
        return int(oct(val)[2:])
    elif op == "bksp":
        return val // 10
    else:
        val_str = str(val)
        for i in range(len(val_str)):
            if val_str[i] == op[0]:
                val_str = val_str[:i] + op[3] + val_str[i+1:]
        return int(val_str)

def generate_possible_values(val, d):
    if d == 3:
        return
    for op in operations:
        new_val = do_op(op, val)
        vals.add(new_val)
        generate_possible_values(new_val, d + 1)

with open("input.txt", "r") as f:
    input = f.read().strip()
    operations = [op for op in input.split(' ')]

vals = set()
generate_possible_values(0, 0)
#print(vals)
res1 = sum(vals)
print(f"Part 1: {res1}")

# Part 2
vals = set()
queue = [0]

while queue:
    val = queue.pop()
    for op in operations:
        new_val = do_op(op, val)
        if 0 <= new_val <= 9999 and new_val not in vals:
            vals.add(new_val)
            queue.append(new_val)

res2 = sum(vals)
print(f"Part 2: {res2}")