from collections import defaultdict


fname = [b']]{', b'^`m', b'2`c', b'2^j', b'2^q', b'AEx', b'b]u', b'Dgj', b'mnv', b'Ng^', b'pgr']
idx = defaultdict(int)
offset = defaultdict(int)
flag = [b'']*len(fname)

# ida_bytes.get_bytes(0x14001d000,4)

idx[fname[0]] = 0
offset[fname[0]] = 2

idx[fname[1]] = 6
offset[fname[1]] = 1

idx[fname[2]] = 5
offset[fname[2]] = 1

idx[fname[3]] = 9
offset[fname[3]] = 1

idx[fname[4]] = 4
offset[fname[4]] = 1

idx[fname[5]] = 1
offset[fname[5]] = 3

idx[fname[6]] = 7
offset[fname[6]] = 2

idx[fname[7]] = 3
offset[fname[7]] = 2

idx[fname[8]] = 10
offset[fname[8]] = 1

idx[fname[9]] = 2
offset[fname[9]] = 1

idx[fname[10]] = 8
offset[fname[10]] = 2


for i in range(len(fname)):
    flag[i] = bytes(x + offset[fname[i]] for x in bytearray(fname[i]))

z = [(idx[fname[i]], flag[i]) for i in range(len(flag))]

z = sorted(z, key=lambda x: x[0])

for i in range(1,len(z)):
    print(z[i][1].decode(), end='')
print(z[0][1].decode())