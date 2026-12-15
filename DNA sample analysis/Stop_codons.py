codons = ["ATG", "GCG", "TAC", "GAT", "TAG", "CCG", "TAA"]
stop_codons = ["TAA", "TAG", "TGA"]

stops = 0

for codon in codons:
    if codon in stop_codons:
        stops += 1
        print(codon)

print(stops)
