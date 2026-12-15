samples = {
    "sample_A": 3,
    "sample_B": 0,
    "sample_C": 5,
    "sample_D": 2,
    "sample_E": 0
}

control_samples = []

control_samples.append("sample_B")
control_samples.append("sample_E")

removed_mutations = samples["sample_C"]

del samples["sample_C"] 

samples.update({"sample_F":1}) 

print("Updated dict", samples)
print("Control samples", control_samples)
print("Mutations from the removed sample", removed_mutations)
