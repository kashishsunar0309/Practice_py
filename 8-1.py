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