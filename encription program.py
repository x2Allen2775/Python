import random
import string

chars  = string.punctuation+string.digits+string.ascii_letters+" "

#string function to call all teh characters

chars=list(chars)

key=chars.copy()

random.shuffle(key)

#ENCRIPTION
plaintext=input("Enter a message to encrypt: ")
ciphertext=""

for letter in plaintext:
    index=chars.index(letter)
    ciphertext+=key[index]

print(f"original message: {plaintext}")
print(f"encriptd message: {ciphertext}")


#DENCRIPTION
ciphertext=input("Enter a message to encrypt: ")
plaintexttext=""

for letter in plaintext:
    index=key.index(letter)
    plaintexttext+=chars[index]


print(f"encriptd message: {ciphertext}")
print(f"original message: {plaintext}")