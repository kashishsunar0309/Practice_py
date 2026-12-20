"""7-5. Movie Tickets: A movie theater charges different ticket prices depending on 
#a person’s age. If a person is under the age of 3, the ticket is free; if they are 
#between 3 and 12, the ticket is $10; and if they are over age 12, the ticket is 
#$15. Write a loop in which you ask users their age, and then tell them the cost 
of their movie ticket."""
while True:
    age_input = input("How old are you? (press Enter to quit): ")
    if age_input == "":
        break

    age = int(age_input)

    if age < 3:
        print("Your ticket is free.")
    elif age <= 12:
        print("Your ticket costs $10.")
    else:
        print("Your ticket costs $15.")
        
"""7-6. Three Exits: Write different versions of either Exercise 7-4 or 7-5 that do 
each of the following at least once:
• Use a conditional test in the while statement to stop the loop.
• Use an active variable to control how long the loop runs.
• Use a break statement to exit the loop when the user enters a 'quit' value."""
#1
prompt = "\nEnter a pizza topping (enter 'quit' when you are finished): "

active = True
while active:
    topping = input(prompt)
    if topping == 'quit':
        active = False
    else:
        print(f"I'll add {topping} to your pizza.")

#2
prompt = "\nEnter a pizza topping (enter 'quit' when you are finished): "

while True:
    topping = input(prompt)
    if topping == 'quit':
        break
    print(f"I'll add {topping} to your pizza.")
    
#3
prompt = "\nEnter a pizza topping (enter 'quit' when you are finished): "

topping = input(prompt)
while topping != 'quit':
    print(f"I'll add {topping} to your pizza.")
    topping = input(prompt)