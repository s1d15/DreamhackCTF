s = b'have a good day! enjoy wargame!'

with open('flag.enc', 'r') as f:
    enc = f.readline().split('0X')

enc = enc[1:]

for i in range(len(enc)):
    if len(enc[i]) % 2 != 0:
        enc[i] = '0'+enc[i]

enc = [int(enc[i],16) for i in range(len(enc))]

length = len(s)

flag = bytearray(b''.ljust(81,b'\x00'))

for i in range(81):
    k = i%length
    flag[i] = (enc[i] - i + s[k]) ^ (s[k] * s[k] + i)

print(flag.decode())
