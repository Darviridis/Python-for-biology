amino_acids = ["Glycine", "Alanine", "Serine", "Valine"]
peptide_bonds = len(amino_acids) - 1

for number, amino_acid in enumerate( amino_acids, start=1):
    print(f"{number}. {amino_acid}")
    
print(f"Amino acids: {len(amino_acids)}")
print(f"Peptide bonds: {peptide_bonds}" )
