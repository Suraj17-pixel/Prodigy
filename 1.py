def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            offset = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - offset + shift) % 26 + offset)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

def main():
    print("\n=== Caesar Cipher ===\n")
    
    while True:
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")
        
        choice = input("\nChoice: ")
        
        if choice == '1':
            msg = input("Message: ")
            shift = int(input("Shift (1-25): "))
            print(f"Encrypted: {encrypt(msg, shift)}\n")
        elif choice == '2':
            msg = input("Message: ")
            shift = int(input("Shift (1-25): "))
            print(f"Decrypted: {decrypt(msg, shift)}\n")
        elif choice == '3':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()