val = ['2', '-3', '4', '-5', '/', '+']

for i in val:
    if i.lstrip('-').isdigit():  # Remove leading '-' for negative numbers
        print(f"{i} is a digit.")
    else:
        print(f"{i} is not a digit.")