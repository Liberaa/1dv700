"""
Simple Encryption / Decryption Program

Implements:
1. Substitution Cipher (alphabet-based, Caesar-style)
2. Transposition Cipher (columnar transposition)

No external security libraries are used.
"""

# Substitution Cipher
# Alphabet-based (letters stay letters)
def substitution_encrypt(text, key):
    """
    Encrypts text using an alphabet-based substitution cipher.
    Only letters are shifted; other characters remain unchanged.
    """
    encrypted = ""
    key = key % 26  # ensure key fits alphabet size

    for char in text:
        if char.isupper():
            encrypted += chr((ord(char) - 65 + key) % 26 + 65)
        elif char.islower():
            encrypted += chr((ord(char) - 97 + key) % 26 + 97)
        else:
            encrypted += char

    return encrypted


def substitution_decrypt(text, key):
    """
    Decrypts text encrypted with the alphabet-based substitution cipher.
    """
    decrypted = ""
    key = key % 26

    for char in text:
        if char.isupper():
            decrypted += chr((ord(char) - 65 - key) % 26 + 65)
        elif char.islower():
            decrypted += chr((ord(char) - 97 - key) % 26 + 97)
        else:
            decrypted += char

    return decrypted


def transposition_encrypt(text, key):
    """
    Encrypts text using a columnar transposition cipher.
    """
    rows = int(key)
    cols = (len(text) + rows - 1) // rows

    # Pad text
    padded_text = text.ljust(rows * cols)

    encrypted = ""
    for col in range(cols):
        for row in range(rows):
            encrypted += padded_text[row * cols + col]

    return encrypted


def transposition_decrypt(text, key):
    """
    Decrypts text encrypted with the transposition cipher.
    """
    rows = int(key)
    cols = (len(text) + rows - 1) // rows

    decrypted = [""] * (rows * cols)
    index = 0

    for col in range(cols):
        for row in range(rows):
            if index < len(text):
                decrypted[row * cols + col] = text[index]
                index += 1

    return "".join(decrypted).rstrip()


# File Processing

def process_file(input_file, output_file, mode, method, key):
    """
    Reads the input file, processes it using the selected cipher,
    and writes the result to the output file.
    """
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()

    if method == "S":
        key = int(key)
        if key < 0 or key > 255:
            raise ValueError("Substitution key must be between 0 and 255.")

        if mode == "E":
            result = substitution_encrypt(content, key)
        else:
            result = substitution_decrypt(content, key)

    elif method == "T":
        if int(key) <= 0:
            raise ValueError("Transposition key must be a positive integer.")

        if mode == "E":
            result = transposition_encrypt(content, key)
        else:
            result = transposition_decrypt(content, key)

    else:
        raise ValueError("Invalid encryption method.")

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(result)


# Main Text
def main():
    mode = input("Do you want to encrypt (E) or decrypt (D)? ").strip().upper()
    method = input("Do you want to use substitution (S) or transposition (T)? ").strip().upper()
    key = input("Input the secret key: ").strip()
    input_file = input("Input the name of the file you want to process: ").strip()

    if mode == "E":
        output_file = input_file.replace(".txt", "_enc.txt")
    else:
        output_file = input_file.replace(".txt", "_dec.txt")

    try:
        process_file(input_file, output_file, mode, method, key)
        if mode == "E":
            print(f"The file has been encrypted and saved as {output_file}")
        else:
            print(f"The file has been decrypted and saved as {output_file}")
    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
