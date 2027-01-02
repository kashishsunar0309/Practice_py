"""
# Approach 1: import the module
import car
my_car = car.make_car('subaru', 'outback', color='blue')
print(my_car)

# Approach 2: import one function
from car import make_car
my_car = make_car('audi', 'a4', color='white')
print(my_car)

# Approach 3: import one function with an alias
from car import make_car as mc
my_car = mc('bmw', 'x5', color='black')
print(my_car)

# Approach 4: import the module with an alias
import car as c
my_car = c.make_car('toyota', 'corolla', color='red')
print(my_car)

# Approach 5: import every function in the module
from car import *
my_car = make_car('honda', 'civic', color='silver')
print(my_car)
"""