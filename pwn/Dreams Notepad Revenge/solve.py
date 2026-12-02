from pwn import *
from z3 import *

HOST, PORT = '0.0.0.0', 31337
HOST, PORT = 'host3.dreamhack.games', 21805

r = remote(HOST, PORT)

pw = [BitVec(b'b%d'%i,8) for i in range(8)]
crc = BitVecVal(0,32)

for b in pw:
    idx = crc ^ ZeroExt(24, b)
    idx &= 0xff
    for _ in range(8):
        idx = If(idx&1 != 0, LShR(idx,1), BitVecVal(0xedb88320,32) ^ LShR(idx,1))
    idx ^= 0xff000000
    crc = idx ^ LShR(crc,8)

s = Solver()
s.add(crc == 0x3b7a535a)
for i, c in enumerate(b'YISF'):
    s.add(pw[i] == c)

print(s.check())
m=s.model()
payload=bytes(m.eval(b).as_long() for b in pw)

r.sendafter(b'password\n', payload)
r.sendafter(b'you?\n', b'xat xlag')

r.sendafter(b'password\n', payload)
r.sendafter(b'you?\n', b'xat f')

r.sendafter(b'password\n', payload)
r.sendafter(b'you?\n', b'c')

r.interactive()