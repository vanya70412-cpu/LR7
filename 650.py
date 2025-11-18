def count_word_frequency(sentence):
    words = sentence.lower().split()
    word_counts = {}
    
    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1
    return word_counts

sentence = input("Введіть речення для підрахунку слів: ")
frequency_dict = count_word_frequency(sentence)

print("Результат підрахунку слів:")
print(frequency_dict)
