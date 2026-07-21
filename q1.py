def character_frequency(text):
    frequency = {}

    for ch in text:
        if ch in frequency:
            frequency[ch] += 1
        else:
            frequency[ch] = 1

    return frequency


string = input("Enter a string: ")

result = character_frequency(string)

print("Character Frequencies:")
for key, value in result.items():
    print(f"{key} : {value}")