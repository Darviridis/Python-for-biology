def check_configuration(configuration):
    
    if configuration == "D":
        return("D-configuration")
    if configuration == "L":
        return("L-configuration")
    
print(check_configuration("D"))
print(check_configuration("L"))
