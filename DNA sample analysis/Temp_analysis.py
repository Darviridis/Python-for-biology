temps = [36.6, 37.2, 38.1, 36.9, 39.0]
hot = 0

for temp in temps:
    if temp > 37.5:
        hot += 1
        print(f"Elevated temperature:{temp}")
        
print(hot)  
