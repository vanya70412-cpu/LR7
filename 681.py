def remove_duplicates(data_list):
    unique_list = []
    
    for item in data_list:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

input_str = input("Введіть послідовність цілих чисел, розділених пропуском: ")
try:
    data_list = [int(x) for x in input_str.split()]
    
    if not data_list:
        print("Вхідний список порожній.")
    else:
        unique_list = remove_duplicates(data_list)
        print("Список після видалення дублікатів:")
        print(unique_list)
except ValueError:
    print("Помилка: введені дані містять нецілочисельні значення.")
