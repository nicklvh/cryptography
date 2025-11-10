alphabet = 'abcdefghijklmnopqrstuvwxyz'
alphabet_UPPER = alphabet.upper()

def encrypt(message, key):
    encrypted_text = ''

    # extend the key to be as long as the message
    key = (key * (len(message) // len(key))) + key[:len(message) % len(key)]

    for i in range(len(message)):
        if message[i] in alphabet:
            message_index = alphabet.index(message[i])
            key_index = alphabet.index(key[i])
            encrypted_index = (message_index + key_index) % len(alphabet)
            encrypted_text += alphabet[encrypted_index]
        elif message[i] in alphabet_UPPER:
            message_index = alphabet_UPPER.index(message[i])
            key_index = alphabet_UPPER.index(key[i])
            encrypted_index = (message_index + key_index) % len(alphabet_UPPER)
            encrypted_text += alphabet[encrypted_index]
        else:
            encrypted_text += message[i]

    return encrypted_text

def decrypt(message, key):
    decrypted_text = ''
    key = (key * (len(message) // len(key))) + key[:len(message) % len(key)]
    for i in range(len(message)):
        if message[i] in alphabet:
            message_index = alphabet.index(message[i])
            key_index = alphabet.index(key[i])
            decrypted_index = (message_index - key_index) % len(alphabet)
            decrypted_text += alphabet[decrypted_index]
        elif message[i] in alphabet_UPPER:
            message_index = alphabet_UPPER.index(message[i])
            key_index = alphabet_UPPER.index(key[i])
            decrypted_index = (message_index - key_index) % len(alphabet_UPPER)
            decrypted_text += alphabet[decrypted_index]
        else:
            decrypted_text += message[i]

    return decrypted_text

option = input("encrypt or decrypt? ")
message = input("Enter message: ")
key = input("Enter key: ")
if option == "encrypt":
    print("encrypted text: " + encrypt(message, key))
elif option == "decrypt":
    print("plain text: " + decrypt(message, key))
else:
    print("invalid option")