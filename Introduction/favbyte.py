# I've hidden some data using XOR with a single byte, but that byte is a secret. Don't forget to decode from hex first.
# 8 bits -> 2^8 = 256 so range of the key will be 0-255


from pwn import *

ciphertext = bytes.fromhex("73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d")

for key in range(256):
    decoded = xor(ciphertext, key)  # xor() works with single-byte key automatically
    try:
        text = decoded.decode()  # convert bytes → string
        # Simple check: is it printable?
        if all(32 <= ord(c) <= 126 for c in text):
            print(f"Key: {key} -> {text}")
    except:
        pass