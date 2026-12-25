# 8-1. Message: Write a function called display_message() that prints one sentence
# telling everyone what you are learning about in this chapter. Call the function,
# and make sure the message displays correctly.

def display_message():
    print("In this chapter, I am learning how to write and call functions in Python.")

display_message()

print("=" * 30)

# 8-2. Favorite Book: Write a function called favorite_book() that accepts one
# parameter, title. Print a message, then call the function with a book title.

def favorite_book(title):
    print(f"One of my favorite books is {title}.")

favorite_book("The Psychology of Money")

"""8-3. T-Shirt: Write a function called make_shirt() that accepts a size and the
text of a message that should be printed on the shirt. The function should print a
sentence summarizing the size of the shirt and the message printed on it.
Call the function once using positional arguments to make a shirt. Call the
function a second time using keyword arguments."""

def make_shirt(size, message):
    print(f"The size of the shirt is {size}, and the message printed on it is: {message}")

make_shirt("small", "Python is fun!")          # positional arguments
make_shirt(size="medium", message="Hello!")    # keyword arguments

"""8-4. Large Shirts: Modify the make_shirt() function so that shirts are large
by default with a message that reads I love Python. Make a large shirt and a
medium shirt with the default message, and a shirt of any size with a different
message."""

def make_shirt_0(size="large", message="I love Python"):
    print(f"The size of the shirt is {size}, and the message printed on it is: {message}")

make_shirt_0()                                    # large shirt, default message
make_shirt_0(size="medium")                       # medium shirt, default message
make_shirt_0("small", "Python is awesome!")       # shirt of any size, different message

"""8-5. Cities: Write a function called describe_city() that accepts the name of
a city and its country. The function should print a simple sentence, such as
Reykjavik is in Iceland. Give the parameter for the country a default value.
Call your function for three different cities, at least one of which is not in the
default country."""

def describe_city(city, country="USA"):
    print(f"{city} is in {country}.")

describe_city("Chicago")                        # uses the default country
describe_city("Bangalore", "India")             # positional arguments
describe_city(city="Berlin", country="Germany") # keyword arguments



"""8-6. City Names: Write a function called city_country() that takes in the name 
of a city and its country. The function should return a string formatted like this:
"Santiago, Chile"
Call your function with at least three city-country pairs, and print the values 
that are returned."""
def city_country(city, country):
    """Return a string in the form 'City, Country'."""
    return f"{city}, {country}"


print(city_country("Santiago", "Chile"))
print(city_country("Kathmandu", "Nepal"))
print(city_country("Reykjavik", "Iceland"))

"""8-7. Album: Write a function called make_album() that builds a dictionary 
describing a music album. The function should take in an artist name and an 
album title, and it should return a dictionary containing these two pieces of 
information. Use the function to make three dictionaries representing different 
albums. Print each return value to show that the dictionaries are storing the 
album information correctly.
Use None to add an optional parameter to make_album() that allows you to 
store the number of songs on an album. If the calling line includes a value for 
the number of songs, add that value to the album’s dictionary. Make at least 
one new function call that includes the number of songs on an album."""
def make_album(artist_name, album_title, num_songs=None):
    album = {"artist_name": artist_name, "album_title": album_title}
    if num_songs is not None:
        album["num_songs"] = num_songs
    return album

print(make_album("yama", "Amma", 10))
print(make_album("carry-minati", "vardan"))
print(make_album("unforgettable", "french-montana", 3))

"""8-8. User Albums: Start with your program from Exercise 8-7. Write a while 
loop that allows users to enter an album’s artist and title. Once you have that 
information, call make_album() with the user’s input and print the dictionary 
that’s created. Be sure to include a quit value in the while loop."""
def make_album_1(artist_name, album_title):
    album = {"artist_name": artist_name, "album_title": album_title}
    return album

while True:
    print("+++++Please Enter the  Artist & Albums & num_songs+++++")
    print("(Enter the (q) to quite the program)")
    artist_name = input("Enter a Artist_name::")
    if artist_name == 'q':
        break
    album_title = input('Enter a Album_name: ')
    if album_title == 'q':
        break

    formatted_answer = make_album_1(artist_name, album_title)
    print(formatted_answer)
    
#8-9. Messages: Make a list containing a series of short text messages. Pass the 
#list to a function called show_messages(), which prints each text message.
def show_messages(messages):
    for message in messages:
        print(message)

text_message = ["Hello i love computer","Hello I love programming","Hello I love Cybersecurity"]
show_messages(text_message)