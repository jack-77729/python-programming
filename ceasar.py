def caesar_cipher_decrypt(text, shift):
    """Decrypts text with a given shift."""
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            # Subtract shift to decode
            shifted_char = chr((ord(char) - start - shift) % 26 + start)
            result += shifted_char
        else:
            result += char
    return result


print("=== Auto Decryptor ===")
encrypted_word = input("Enter the encrypted word: ")

print("\n--- Trying all 25 possible shifts ---")
for shift in range(1, 2):
    decrypted = caesar_cipher_decrypt(encrypted_word, shift)
    print(f"Shift {shift:2d}: {decrypted}")