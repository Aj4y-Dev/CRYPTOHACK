from pwn import *

text = b"label"
key = 13

encoded = xor(text, key)

print(encoded)