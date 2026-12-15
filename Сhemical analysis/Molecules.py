polar_molecules = ["H2O", "NH3", "HCl"]
nonpolar_molecules = ["O2", "N2", "CO2"]
molecule = "H2O" 

if molecule in polar_molecules:
    print("Polar molecule")

elif molecule in nonpolar_molecules:
    print("Nonpolar molecule")

else:
    print("Unknown molecule")
