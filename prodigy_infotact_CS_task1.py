"""c
Caesar Cipher Tool
Author: Siya Makhija cl
Description: A script to encrypt and decrypt text using alphabetical shifts.
"""

def caesar_algorithm(text, shift, mode='encrypt'):
    """
    Core algorithm to shift characters based on ASCII values.
    """
    processed_text = ""
    
    # If decrypting, move the shift in the opposite direction
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        # Process only alphabetical letters
        if char.isalpha():
            # Set ASCII offset (65 for Uppercase, 97 for Lowercase)
            start = ord('A') if char.isupper() else ord('a')
            
            # 1. Normalize char to 0-25 range
            # 2. Apply shift
            # 3. Use modulo % 26 to handle 'Z' to 'A' wrap-around
            new_pos = (ord(char) - start + shift) % 26
            
            # Convert back to character and append
            processed_text += chr(new_pos + start)
        else:
            # Leave punctuation and spaces unchanged
            processed_text += char
            
    return processed_text

def main():
    print("--- Caesar Cipher Interface ---")
    message = input("Enter your message: ")
    try:
        shift_value = int(input("Enter shift (1-25): "))
        
        encrypted = caesar_algorithm(message, shift_value, 'encrypt')
        decrypted = caesar_algorithm(encrypted, shift_value, 'decrypt')

        print(f"\nOriginal:  {message}")
        print(f"Encrypted: {encrypted}")
        print(f"Decrypted: {decrypted}")
    except ValueError:
        print("Error: Please enter a valid integer for the shift value.")

if __name__ == "__main__":
    main()