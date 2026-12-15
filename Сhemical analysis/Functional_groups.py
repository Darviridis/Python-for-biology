functional_groups = {"Hydroxyl":"-OH", "Carboxyl":"-COOH", "Amino":"-NH2", "Aldehyde":"-CHO", "Carbonyl":"C=O"}
group = "Hydroxyl"

if group in functional_groups:
    print(functional_groups[group])
else:
    print("Unknown functional group")
