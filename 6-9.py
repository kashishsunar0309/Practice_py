#6-9. Favorite Places: Make a dictionary called favorite_places. Think of three 
#names to use as keys in the dictionary, and store one to three favorite places for 
#each person. To make this exercise a bit more interesting, ask some friends to 
#name a few of their favorite places. Loop through the dictionary, and print each 
#person’s name and their favorite places.
favorite_place = {
    'bob':['kathmandu','vinland-saga','beging'],
    'alice':['berlin','moscow','new-york'],
    'raj':['tokyo','hong-kong','washinton']
}
for name,places in favorite_place.items():
    print(f"{name.title()} Favorite_place:")
    
    for place in places:
        print(f'\t {place}')

#6-10. Favorite Numbers: Modify your program from Exercise 6-2 (page 98) so 
#each person can have more than one favorite number. Then print each person’s 
#name along with their favorite numbers.
favorite_number = {
    "kashish": [3,4],
    "kripesh": [7,9],
    "roshan": [10,23],
    "deepson":[18,34],
    "haaland": [9,67],
}
#for number in favorite_number:
#    print(number, favorite_number[number])
for name, number in favorite_number.items():
    print(f"{name.title()}'s favorite number is {number}.")
    
#6-11. Cities: Make a dictionary called cities. Use the names of three cities as 
#keys in your dictionary. Create a dictionary of information about each city and 
#include the country that the city is in, its approximate population, and one fact 
#about that city. The keys for each city’s dictionary should be something like 
#country, population, and fact. Print the name of each city and all of the infor
#mation you have stored about it
cities = {
    'Bangalore': {
        'country': 'India',
        'population': 13600000,
        'fact': 'Known as the Silicon Valley of India',
    },
    'Washington': {
        'country': 'USA',
        'population': 700000,
        'fact': 'Home to the White House',
    },
    'Berlin': {
        'country': 'Germany',
        'population': 3700000,
        'fact': 'Has more bridges than Venice',
    },
}
for city, info in cities.items():
    print(f"The city is {city}:")
    for key, value in info.items():
        print(f"{key.title()}: {value}")
    print()
    
#6-12. Extensions: We’re now working with examples that are complex enough 
#that they can be extended in any number of ways. Use one of the example pro
#grams from this chapter, and extend it by adding new keys and values, chang
#ing the context of the program, or improving the formatting of the output.
cities = {
    'Bangalore': {
        'country': 'India',
        'population': 13600000,
        'language': 'Kannada, English',
    },
    'Washington': {
        'country': 'USA',
        'population': 700000,
        'language': 'English',
    },
    'Berlin': {
        'country': 'Germany',
        'population': 3700000,
        'language': 'German',
    },
}

for city, info in cities.items():
    print(f"The city is {city}:")
    for key, value in info.items():
        print(f"{key.title()}: {value}")
    print()