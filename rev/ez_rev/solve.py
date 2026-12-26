def shift_right(s, n):
    return s[-n:] + s[:-n]

def shift_left(s, n):
    return s[n:] + s[:n]

enc = b'|l|GHyRrsfwxmsIrietznhIhj'
key = b'qksrkqs'

def xor_with_key(buf, key):
    return bytes(buf[i]^key[i%len(key)] for i in range(len(buf)))

enc = shift_left(enc, 3)
enc = xor_with_key(enc, key)
enc = shift_right(enc, 3)
enc = xor_with_key(enc, key)
enc = shift_left(enc, 3)

print(enc)