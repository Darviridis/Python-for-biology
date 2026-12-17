solutions = [
    {"name": "Solution_A", "ph": 3.2},
    {"name": "Solution_B", "ph": 7.0},
    {"name": "Solution_C", "ph": 9.4},
    {"name": "Solution_D", "ph": 5.6},
    {"name": "Solution_E"}
]

Acidic = 0
Neutral = 0
Basic = 0

for value in solutions:
    print(f"Name: {value['name']}")
    try:
        ph = value["ph"]
    except KeyError:
        print("pH value is missing")  

    if ph < 7:
        print("Acidic")
        Acidic +=1
    

    elif ph == 7: 
        print("Neutral")
        Neutral +=1
         
 
    else:  
        print("Basic")
        Basic +=1


print(f"Acidic: {Acidic}")
print(f"Neutral:{Neutral}")        
print(f"Basic: {Basic}")
  
