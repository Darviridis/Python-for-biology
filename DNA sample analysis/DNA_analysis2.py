samples = {
    "DNA001": {
        "organism": "Human",
        "type": "Mammal",
        "sequence": "ATGCGATCGATCGTAGCTAG"
    },
    "DNA002": {
        "organism": "Mouse",
        "type": "Mammal",
        "sequence": "ATGCGATCGTTAGCTAGCTA"
    },
    "DNA003": {
        "organism": "E.coli",
        "type": "Bacteria",
        "sequence": "ATGTTTCGATCGATCG"
    },
    "DNA004": {
        "organism": "Arabidopsis",
        "type": "Plant",
        "sequence": "ATGCCCGGGAAATTTB"
    }
}

for number, (key, value) in enumerate(samples.items(), start=1):
    print(f"Sample {number}: {key}")
    print(f"Organism: {value['organism']}")
    print(f"Type: {value['type']}")
    print("DNA length:", len(value["sequence"]))


for key, value in samples.items():
    sequence = value["sequence"]

    A = sequence.count("A")
    T = sequence.count("T")
    G = sequence.count("G")
    C = sequence.count("C")

    gc_content = (G + C) / (A + T + G + C) * 100

    print(f"Organism: {value['organism']}")
    print(f"DNA length: {len(sequence)}")
    print(f"A: {A}")
    print(f"T: {T}")
    print(f"G: {G}")
    print(f"C: {C}")
    print(f"GC content: {gc_content}%")
    print()

for key, value in samples.items():
    sequence = value["sequence"]

    if set(sequence).issubset({"A", "T", "G", "C"}) and len(sequence) > 0:
        print(f"{key}: Valid sequence")
    else:
        print(f"{key}: Invalid sequence")
