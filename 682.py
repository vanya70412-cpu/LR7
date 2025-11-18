def generate_combinations(digits_str):
    string_maps = {'1': 'abc', '2': 'def', '3': 'ghi', '4': 'jkl', 
                   '5': 'mno', '6': 'pqrs', '7': 'tuv', '8': 'wxy', '9': 'z'}
    
    if len(digits_str) != 2 or not digits_str.isdigit():
        return None 

    digit1 = digits_str[0]
    digit2 = digits_str[1]
    
    if digit1 not in string_maps or digit2 not in string_maps:
        return None 
    
    letters1 = string_maps[digit1]
    letters2 = string_maps[digit2]
    
    combinations = []
    for char1 in letters1:
        for char2 in letters2:
            combinations.append(char1 + char2)
            
    return combinations

digits_input = input("Введіть рівно дві цифри від 1 до 9 (наприклад, 12): ")
result = generate_combinations(digits_input)

if result is None:
    print("Помилка: Необхідно ввести дві цифри в діапазоні 1-9.")
else:
    print("Можливі комбінації:")
    print(result)
