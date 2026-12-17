def compare_epimers(sugar_1, sugar_2, different_carbon):
    print(f"{sugar_1} and {sugar_2} are epimers at carbon {different_carbon}")
    return(sugar_1, sugar_2, different_carbon)
    

result = compare_epimers("Glucose", "Galactose", 4)
    
print(result)
