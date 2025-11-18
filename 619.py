def check_vowel_or_consonant(letter):
    letter = letter.lower()
    vowels = "aeiouy"
    
    if len(letter) != 1:
        return "Некоректний ввід"
    
    if not letter.isalpha():
        return "Некоректний ввід"
        
    if letter in vowels:
        return True
    else:
        return False

user_input = input("Введіть одну літеру для перевірки (a-z): ")
result = check_vowel_or_consonant(user_input)

if result == "Некоректний ввід":
    print("Помилка. Будь ласка, введіть лише одну літеру англійського алфавіту.")
elif result:
    print("Результат: True (Голосна)")
else:
    print("Результат: False (Приголосна)")
