glossary = {
    'string': 'A series of characters, written inside quotes.',
    'list': 'An ordered collection of items that can be changed.',
    'tuple': 'An ordered collection of items that cannot be changed.',
    'dictionary': 'A collection of key-value pairs.',
    'loop': 'A way to repeat a block of code for each item in a collection.',
    # five new terms
    'variable': 'A name that stores a value in a program.',
    'function': 'A named block of code that does one job when it is called.',
    'integer': 'A whole number with no decimal part.',
    'boolean': 'A value that is either True or False.',
    'comment': 'A note in the code, starting with #, that Python ignores.',
}

for word, meaning in glossary.items():
    print(f"{word.title()}:\n    {meaning}\n")