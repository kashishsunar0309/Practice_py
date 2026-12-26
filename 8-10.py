"""8-10. Sending Messages: Start with a copy of your program from Exercise 8-9. 
Write a function called send_messages() that prints each text message and 
moves each message to a new list called sent_messages as it’s printed. After 
calling the function, print both of your lists to make sure the messages were 
moved correctly."""
def show_messages(messages):
    """Print each text message in the list."""
    for message in messages:
        print(message)


def send_messages(messages, sent_messages):
    """Print each message and move it to sent_messages."""
    while messages:
        current_message = messages.pop(0)  # Remove from the front to keep order
        print(current_message)
        sent_messages.append(current_message)


# Original list of text messages
text_messages = [
    "Hi there!",
    "How was your day?",
    "Are we still meeting tomorrow?",
]

# Empty list that will hold the sent messages
sent_messages = ['']

send_messages(text_messages, sent_messages)

# Print both lists to confirm the messages moved correctly
print("\nText messages:", text_messages)
print("Sent messages:", sent_messages)