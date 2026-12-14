#6-7. People: Start with the program you wrote for Exercise 6-1 (page 98). Make 
#two new dictionaries representing different people, and store all three dictionar
#ies in a list called people. Loop through your list of people. As you loop through 
#the list, print everything you know about each person.
informations_1 = {
    "first_name": "kripesh",
    "last_name": "subedi",
    "age": 21,
    "Country": "Australia",
}
informations_2 = {
    "first_name": "ram",
    "last_name": "shreath",
    "age": 21,
    "Country": "America",
}
informations_3 = {
    "first_name": "deepu",
    "last_name": "gyawali",
    "age": 21,
    "Country": "Japan",
}
people = [informations_1,informations_2,informations_3]
for person in people:
    print(f"Full_name:{person['first_name']} {person['last_name']}")
    print(f"Age:{person['age']}")
    print(f"Country:{person['Country']}")
    print()
    
# 6-8. Pets: Make several dictionaries representing different pets, store them
# in a list called pets, and print everything known about each pet.
pet_1 = {
    "animal": "dog",
    "owner": "kripesh",
    "name": "bruno",
}
pet_2 = {
    "animal": "cat",
    "owner": "ram",
    "name": "whiskers",
}
pet_3 = {
    "animal": "rabbit",
    "owner": "deepu",
    "name": "snowball",
}
pet_4 = {
    "animal": "parrot",
    "owner": "sita",
    "name": "kiwi",
}

pets = [pet_1, pet_2, pet_3, pet_4]

for pet in pets:
    print(f"Animal: {pet['animal'].title()}")
    print(f"Name: {pet['name'].title()}")
    print(f"Owner: {pet['owner'].title()}")
    print()