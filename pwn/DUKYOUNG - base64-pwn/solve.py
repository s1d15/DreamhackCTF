from pwn import *

context.arch='amd64'

HOST, PORT = 'host3.dreamhack.games', 15280
r = remote(HOST, PORT)
# r = process('deploy/prob')

payload=bytearray(b'cat flag')

for i in range(len(payload)):
    payload[i] = payload[i]^0x55
    payload[i] = ((payload[i] << 1) | (payload[i] >> 7)) & 0xff
r.sendlineafter(b'? ', base64.b64encode(payload))

r.interactive()