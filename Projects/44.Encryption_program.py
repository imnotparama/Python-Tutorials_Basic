#Python encrytion program
import random
import string

chars = string.ascii_letters+string.digits+string.punctuation+" "
chars = list(chars)
key =['k', '}', '-', 'p', 'z', '.', 't', '!', '`',
    '[', 'x', '2', 'w', '&', 'N', ')', 'I', 'E', '7', 'M', 'W',
    '8', '>', 'Q', 'R', '$', 'D', 'v', 'O', 'C', 'A', '*', '6', 'l',
    '_', '=', '<', '/', ':', '^', 'h', 'T', '%', 'Y', 'i', 'L', ',', 'V',
    'n', 'f', '|', '(', '5', 'b', '?', 'S', '{', 'a', '9', 's', 'P', 'J',
    'H', 'g', '1', ';', 'B', 'd', '@', '#', '~', 'j', 'Z', "'", 'c', 'm',
    ' ', 'G', 'U', '+', 'o', ']', 'r', '0', 'q', 'X', 'e', 'u', 'F',
    '3', '|', 'y', '4', 'K', '"']

def main():
    user = input("Do You want to Encrypt or Decrypt (E/D): ").upper()
    #Encript
    if user == "E":
        Original_text = input("Enter your Message to encrypt : ")
        encrypted_text = ""
        for letter in Original_text:
            index = chars.index(letter)
            encrypted_text = encrypted_text  + key[index]
        print(f"Encrypted text is : {encrypted_text}")
    #Decrypt


    elif user == "D":
        decrypted_text = input("Enter your Message to Decript : ")
        Og_text = ""
        for letter in decrypted_text:
            index_ = key.index(letter)
            Og_text = Og_text + chars[index_]
        print(f"Decrypted Message is : {Og_text}" )
    else:
        print("Invalid input Enter E for Encrypt or D for Decrypt")
if __name__ == "__main__":
    main()
    replay = input("Do you want to Use (Y/N) : ").upper()
if replay == "Y":
    main()
else:
    print("Good Bye")