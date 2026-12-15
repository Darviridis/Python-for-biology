molecules = {
    "Molecule_A": {
        "configuration": "R",
        "type": "Chiral"
    },
    "Molecule_B": {
        "configuration": "S",
        "type": "Chiral"
    },
    "Molecule_C": {
        "configuration": "None",
        "type": "Achiral"
    }
}

for name, value in molecules.items():
    print(f"Name: {name}")
    print(f"Configuration: {value['configuration']}")
    print(f"Type: {value['type']}")

    if value["type"] == "Chiral":
        print("Chiral molecule detected")
