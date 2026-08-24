#items=["Chloe","Suzan","Paul","Jake"]
#For 3 items the total number of subsets is 2^3..=8

items=["A","B","C"]
n=len(items)
print(n)
total_subset=2**n
print(total_subset)

#
mask=0
while mask< total_subset:
    bit2=(mask>>2)&1
    bit1=(mask>>1)&1
    bit0=mask&1
    print("Mask,BCA=",bit1,bit2,bit0)
    mask=mask+1

#Bit probe
sample=7
print("Sample:",sample)
print("Binary:",bin(sample)[2:])
j=0
while j<n:
    probe=1<<j
    if sample&probe:
        print("Bit",j,"is set,so item",items[j],"is selected.")
    else:
        print("Bit",j,"is not set,so",items[j],"is not selected")
        j= j+1
        break

