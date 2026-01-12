def string_characters(text):
    for char in text:
        yield char

for ch in string_characters("Python"):
    print(ch)
