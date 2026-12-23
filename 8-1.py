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