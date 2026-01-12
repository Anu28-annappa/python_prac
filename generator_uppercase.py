def uppercase_characters(text):
    for char in text:
        yield char.upper()

for ch in uppercase_characters("PyThOn"):
    print(ch)
