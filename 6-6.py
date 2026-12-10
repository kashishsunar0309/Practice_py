#6-6. Polling: Use the code in favorite_languages.py (page 96).
#• Make a list of people who should take the favorite languages poll. Include 
#some names that are already in the dictionary and some that are not.
#• Loop through the list of people who should take the poll. If they have 
#already taken the poll, print a message thanking them for responding. 
#If they have not yet taken the poll, print a message inviting them to take 
#the poll.
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}

# People who should take the poll: some already responded, some haven't
poll_list = ['jen', 'sarah', 'edward', 'phil', 'alice', 'mark']

for name in poll_list:
    if name in favorite_languages:
        print(f"Thank you for responding, {name.title()}!")
    else:
        print(f"Hi {name.title()}, please take our favorite languages poll.")