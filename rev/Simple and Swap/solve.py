from pwn import *

HOST, PORT = 'host3.dreamhack.games', 22880
r = remote(HOST, PORT)

def rot(a):
    return (a >> 4 | a << 4) & 0xff

target = b'o\rn\x80\x10"\xf4p\xd5R\x83t%\x16G8'
key = bytes(rot((target[i]-i) ^ 0x5a) for i in range(16))

r.sendlineafter(b': ', key)
r.interactive()