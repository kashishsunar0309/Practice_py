#8-10. Sending Messages: Start with a copy of your program from Exercise 8-9. 
#Write a function called send_messages() that prints each text message and 
#moves each message to a new list called sent_messages as it’s printed. After 
#calling the function, print both of your lists to make sure the messages were 
#moved correctly.
def send_messages(messages, sent_messages):
    """Print each message and move it to sent_messages."""
    while messages:
        current_message = messages.pop()
        print(current_message)
        sent_messages.append(current_message)

messages = ['hi there', 'how are you?', 'see you later', 'good morning']
sent_messages = ['']

send_messages(messages, sent_messages)

print("Messages:", messages)
print("Sent messages:", sent_messages)

#8-11. Archived Messages: Start with your work from Exercise 8-10. Call the func
#tion send_messages() with a copy of the list of messages. After calling the func
#tion, print both of your lists to show that the original list has retained its messages

def send_message_0(message_0, sent_message_0):
    """Print each message and move it to sent_message_0."""
    while message_0:
        current_message = message_0.pop()
        print(current_message)
        sent_message_0.append(current_message)

message_0 = ['hi there', 'how are you?', 'see you later', 'good morning']
sent_message_0 = ['']

# Pass a copy so the original list keeps its messages
send_message_0(message_0[:], sent_message_0)

print("Original messages:", message_0)
print("Sent messages:", sent_message_0)


#8-12. Sandwiches: Write a function that accepts a list of items a person wants 
#on a sandwich. The function should have one parameter that collects as many 
#items as the function call provides, and it should print a summary of the sand
#wich that’s being ordered. Call the function three times, using a different num
#ber of arguments each time.
def make_sandwich(*items):
    """Print a summary of the sandwich being ordered."""
    print("Sandwich order:")
    for item in items:
        print(f"  - {item}")
    print(f"Total ingredients: {len(items)}\n")


make_sandwich("turkey")
make_sandwich("ham", "cheese", "lettuce", "tomato")
make_sandwich("roast beef", "swiss", "onion", "mustard", "pickles", "sprouts")


#8-13. User Profile: Start with a copy of user_profile.py from page 148. Build a 
#profile of yourself by calling build_profile(), using your first and last names 
#and three other key-value pairs that describe you.
# 8-13. User Profile
def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    profile = {}
    profile['first_name'] = first
    profile['last_name'] = last
    for key, value in user_info.items():
        profile[key] = value
    return profile

# Replace these with your own first name, last name, and details
my_profile = build_profile('ada', 'lovelace',
                           location='london',
                           field='mathematics',
                           hobby='chess')
print(my_profile)


"""8-14. Cars: Write a function that stores information about a car in a diction
ary. The function should always receive a manufacturer and a model name. It 
should then accept an arbitrary number of keyword arguments. Call the func
tion with the required information and two other name-value pairs, such as a 
color or an optional feature. Your function should work for a call like this one:
car = make_car('subaru', 'outback', color='blue', tow_package=True)
Print the dictionary that’s returned to make sure all the information was 
stored correctly."""

# 8-14. Cars
def make_car(manufacturer, model, **car_info):
    """Store information about a car in a dictionary."""
    car = {}
    car['manufacturer'] = manufacturer
    car['model'] = model
    for key, value in car_info.items():
        car[key] = value
    return car

car = make_car('subaru', 'outback', color='blue', tow_package=True)
print(car)