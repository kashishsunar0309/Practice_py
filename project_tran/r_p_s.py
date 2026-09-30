import random

print("Rock Paper Scissors")
score = 0

for i in range(1, 10):
    choice = input("Enter your choice: ")
    comp_choice = random.choice(['rock', 'paper', 'scissors'])
    
    if choice == comp_choice:
        print(f"Tie! Both chose {choice}")
    elif (comp_choice == 'rock' and choice == 'scissors') or \
         (comp_choice == 'paper' and choice == 'rock') or \
         (comp_choice == 'scissors' and choice == 'paper'):
        print(f"You lost! Computer chose {comp_choice}")
        score -= 1
    else:
        print(f"You won! Computer chose {comp_choice}")
        score += 1

print(f"Final score: {score}")