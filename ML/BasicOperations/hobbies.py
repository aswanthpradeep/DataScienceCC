
hobbies_A = {"swimming", "walking", "reading", "dancing"}
hobbies_B = {"writing", "swimming", "cooking", "reading"}

common_hobbies = hobbies_A.intersection(hobbies_B)
unique_to_A = hobbies_A.difference(hobbies_B)
all_hobbies = hobbies_A.union(hobbies_B)

print("Common hobbies:", common_hobbies)
print("Hobbies unique to Student A:", unique_to_A)
print("All hobbies (combined):", all_hobbies)
