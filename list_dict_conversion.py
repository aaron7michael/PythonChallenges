"""
From: https://www.boot.dev/challenges/536abc6f-a3e2-40d0-b58c-2275a88aa722

Complete two functions in main.py:

list_to_dict(pairs)
- pairs will be a list of 2-item lists, where:
- index 0 is the key (a string)
- index 1 is the value (a number)
- Convert this list into a dictionary and return it.

dict_to_list(mapping)
- mapping will be a dictionary.
- Convert this dictionary into a list of 2-item lists in the format: [key, value]
- Return the resulting list.
- The order of items in the list should follow the dictionary's insertion order (the order the keys appear in the dictionary).
"""

def list_to_dict(pairs):
    new_dict = dict()
    for pair in pairs:
        new_dict[pair[0]] = pair[1]
    return new_dict

def dict_to_list(mapping):
    new_list = list()
    for key in mapping:
        new_list.append([key, mapping[key]])
    return new_list
