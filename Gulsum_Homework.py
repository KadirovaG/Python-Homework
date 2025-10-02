"""

1. Write a Python program to convert a list to a list of dictionary.

"""
color_names = ["Black", "Red", "Maroon", "Yellow"]
color_codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]

result = []
for i in range(len(color_names)):
    result.append({"color_name": color_names[i], "color_code": color_codes[i]})

print(result)

"""

2. Write a Python to remove duplicate dictionary entires from a given list.

"""

list1 = [
    {"color_name": "Black", "color_code": "#000000"},
    {"color_name": "Red", "color_code": "#FF0000"},
    {"color_name": "Black", "color_code": "#000000"},  
    {"color_name": "Maroon", "color_code": "#800000"},
    {"color_name": "Red", "color_code": "#FF0000"},    
]

result = []
for d in list1:
    if d not in result:   
        result.append(d)

print(result)
