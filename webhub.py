from logging import config


def greet_student(name):
    message = f"Hello, {name}! Welcome to the class."
    return message
result = greet_student ("Ada")
print(result)
print(greet_student("Grace"))
print(greet_student("Alan"))

def sum_all(*args):
    return sum(args)
print(sum_all(1, 2))
print(sum_all(1, 2, 3, 4, 5))
print(sum_all())


def build_config(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

build_config(first_name="John", last_name="Doe", age=30, city="New York")


import pandas as pd
import numpy as np
print('installation successful')