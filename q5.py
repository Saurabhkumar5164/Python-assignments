def caesar_encrypt(text, shift):
    encrypted = ""

    for ch in text:

        if ch.isalpha():

            if ch.isupper():
                encrypted += chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))

            else:
                encrypted += chr((ord(ch) - ord('a') + shift) % 26 + ord('a'))

        else:
            encrypted += ch

    return encrypted


message = input("Enter message: ")
shift = int(input("Enter shift value: "))

cipher = caesar_encrypt(message, shift)

print("Encrypted Message:", cipher)