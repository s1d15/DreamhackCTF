flag = [220, 211, 180, 230, 192, 22, 341, 220, 227, 341, 139, 163, 355, 293, 333, 196, 142, 216, 376, 133, 248, 26, 342, 378, 231, 149, 145, 173, 185, 1, 10, 198]
key = ["h", "o", "t", "_", "h", "o", "t", "_", "s", "u", "m", "m", "m", "e", "r", "r"]

def gen(n):
    return ((n**3)%256) ^ ord(key[len(key)-((n%len(key))+1)])

dec = []
for i in range(len(flag)):
    n = len(key)
    char = (flag[i] ^ ord(key[i%n])) - gen(i)
    dec.append(char)

print(''.join(chr(x) for x in dec))