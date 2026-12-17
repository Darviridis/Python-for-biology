def get_sugar_type(carbon_atoms):
    if carbon_atoms == 3:
        return "Triose"
    elif carbon_atoms == 4:
        return "Tetrose"
    elif carbon_atoms == 5:
            return "Pentose"
    elif carbon_atoms == 6:
            return "Hexose"

print(get_sugar_type(3))
print(get_sugar_type(5))
print(get_sugar_type(6))
