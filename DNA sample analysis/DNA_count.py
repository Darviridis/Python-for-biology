dna = "ATGGCGTACG"

print(len(dna))

gc=0
for letter in dna:
    if letter == "G" or letter == "C":
        gc+=1

print(gc)
print(gc / len(dna) * 100)
