def wrap_with_tag(tag_name, content):
    opening_tag = "<" + tag_name + ">"
    closing_tag = "</" + tag_name + ">"
    return opening_tag + content + closing_tag

tag = input("Введіть назву HTML тега (наприклад, strong): ")
text = input("Введіть текст, який потрібно обгорнути тегом: ")

result = wrap_with_tag(tag, text)

print("Отриманий HTML-код:")
print(result)
