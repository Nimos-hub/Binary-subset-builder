
items = ["A", "B", "C"]
n = len(items)
total_subsets = 2 ** n

print("Items:", items)
print("Number of items:", n)
print("Total subsets: 2 ^", n, "=", total_subsets)


# ------------------------------------------------
# POWER SET

print("For", n, "items, we can create", total_subsets, "subsets.")

#Mask
mask = 0

while mask < total_subsets:
    bit2 = (mask >> 2) & 1
    bit1 = (mask >> 1) & 1
    bit0 = mask & 1

    print("Mask", mask, "-> [C][B][A] =", bit2, bit1, bit0)

    mask = mask + 1


#Probe
sample = 5   #

print("Sample Mask:", sample)
print("Binary:", bin(sample))

j = 0

while j < n:
    probe = 1 << j

    if sample & probe:
        print("Bit", j, "is set, so item", items[j], "is selected.")
    else:
        print("Bit", j, "is not set, so item", items[j], "is not selected.")

    j = j + 1


#Enumerate all subsets using two loops.

mask = 0

while mask < total_subsets:
    subset = []

    j = 0
    while j < n:
        probe = 1 << j

        if mask & probe:
            subset.append(items[j])

        j = j + 1

    print("Mask", mask, "->", subset)

    mask = mask + 1


#Bit Difference
def bit_difference(a, b):
    difference_count = 0

    while a > 0 or b > 0:
        last_bit_a = a & 1
        last_bit_b = b & 1

        if last_bit_a != last_bit_b:
            difference_count = difference_count + 1

        a = a >> 1
        b = b >> 1

    return difference_count




