# caesar_cipher.py

def encrypt_caesar(plaintext, key):
    """Encrypts plaintext using Caesar Cipher"""
    ciphertext = ""
    for char in plaintext:
        if char.isalpha():
            shift = key % 26
            if char.isupper():
                ciphertext += chr((ord(char) - 65 + shift) % 26 + 65)
            else:
                ciphertext += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            ciphertext += char
    return ciphertext

def decrypt_caesar(ciphertext, key):
    """Decrypts ciphertext using Caesar Cipher"""
    return encrypt_caesar(ciphertext, -key)
