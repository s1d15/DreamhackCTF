enc = b'Please_input_the_correct_new_year_greetings_at_this_problem'
key = ['0xC313A0A11150D18LL', '0x2C37426D44472F19LL', '0x1B1A3A1704000F00LL', '0x1301263B1904312ALL', '0x361F06041A0A3E17LL', '0x2C1018043E1C3E2C070202LL', '0x1F0004160A151F2BLL']

key = [x[2:-2] for x in key]

for i in range(len(key)):
    if len(key[i]) % 2 != 0:
        key[i] = '0'+key[i]

key = b''.join([bytes.fromhex(x)[::-1] for x in key])
flag = b'DH{' + bytes(enc[i]^key[i] for i in range(len(enc))) + b'}'

print(flag)