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