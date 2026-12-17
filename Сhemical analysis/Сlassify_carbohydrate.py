def classify_carbohydrate(name, units):
    if units == 1: 
        return("Monosaccharide")
    if units == 2:
        return("Disaccharide")
    if units > 2:
        return("Polysaccharide") 

print(classify_carbohydrate("Glucose", 1))
print(classify_carbohydrate("Sucrose", 2))
print(classify_carbohydrate("Starch", 100))
