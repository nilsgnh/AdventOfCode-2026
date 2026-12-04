# Part 1
with open("input.txt", "r") as f:
    codes = [line.strip() for line in f.readlines()]

res1 = 0

for barcode in codes:
    print(barcode)
    for length in range(1, len(barcode)+1):
        repeat = True
        for i in range(0, length):
            act_color = None
            if barcode[i] == "?":
                for j in range(i, len(barcode), length):
                    if not act_color:
                        if barcode[j] != "?":
                            act_color = barcode[j]
                    else:
                        if barcode[j] != "?" and barcode[j] != act_color:
                            repeat = False
                            break 
            else: 
                for j in range(i, len(barcode), length):
                    if barcode[j] != "?" and barcode[j] != barcode[i]:
                        repeat = False
                        break
            if not repeat:
                break
        if repeat:
            print(f"WWiederholtes Pattern mit Länge {length} gefunden für Barcode \"{barcode}\"")
            res1 += length
            break

print(f"Part 1: {res1}")

# Part 2
with open("input.txt", "r") as f:
    one_code = f.read().replace("\n", "")

for length in range(1, len(one_code)+1):
    #print(f"Aktuelle Länge: {length}")
    repeat = True
    for i in range(0, length):
        act_color = None
        if one_code[i] == "?":
            for j in range(i, len(one_code), length):
                if not act_color:
                    if one_code[j] != "?":
                        act_color = one_code[j]
                else:
                    if one_code[j] != "?" and one_code[j] != act_color:
                        repeat = False
                        break 
        else: 
            for j in range(i, len(one_code), length):
                if one_code[j] != "?" and one_code[j] != one_code[i]:
                    repeat = False
                    break
        if not repeat:
            break
    if repeat:
        print(f"Part 2: {length}")
        break
