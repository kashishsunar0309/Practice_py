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