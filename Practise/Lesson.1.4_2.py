list = []

def add_family_member(name, age ,height):
    family_member = {
        "name": name,
        "age": age,
        "height" : height,
    }
    list.append(family_member)
    print(f"Added: {name} - {age} - {height}cms ")

add_family_member( "Father", 40, 156)
add_family_member("Mother", 37, 140)
add_family_member( "Daughter", 19, 136)
add_family_member("Son", 15, 126)
add_family_member("Daughter", 12, 95)

print("---")
print("Number of family members = ", len(list))
print(list)