#!/usr/bin/env python3                                                                                                      
from base64 import b64encode, b64decode
from binascii import hexlify, unhexlify

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# Plaintext we want to encrypt 
plainText = "Welcome to SCN"
original_ciphertext = ""
# Default the IV as a 16-byte hex string                                                                                    
iv = bytearray.fromhex("ffeeddccbbaa00112233445566778899")

# Hard code the key                                                                          
key = "hello "

k = key.strip()
print(f"Original key: {k}")

# Pad the key if necessary to get a 16-character key (128-bit key)        
# Work out the length of the key and add required padding if necessary                                                                                     
if len(k) < 16:
    key = k+ '*'*(16-len(k))
    print(f"Padded key: {key}\n")

# Encrypt the message
cipher = AES.new(key=bytearray(key, encoding='utf-8'), mode=AES.MODE_CBC, iv=iv)
original_ciphertext = cipher.encrypt(pad(plainText.encode('utf-8'), AES.block_size))

# Encode  the ciphertext as a base64 string 
ciphertext_base64 = b64encode(original_ciphertext).decode("utf-8")

print("We cannot print the ciphertext as it is not ASCII. We will print the ciphertext in Base64 and Hexadecimal instead")
print(f"The ciphertext in Base64 is: {ciphertext_base64}")
print(f"The ciphertext in Hexadecimal is: {hexlify(original_ciphertext)}\n")

# Decrypt the binary ciphertext                                                                                         
cipher = AES.new(key=bytearray(key, encoding='utf-8'), mode=AES.MODE_CBC, iv=iv)
decodedText = unpad(cipher.decrypt(original_ciphertext), AES.block_size).decode("utf-8")

print(f"Decrypted Text (in ASCII) is: {decodedText}")

# Check if the decrypted text matches the original plaintext                                                                          
if str(decodedText) == plainText:
    print("SUCCESS: decrypted text matches the original plaintext")
else:
    print("ERROR: decrypted text does not match the original plaintext")


