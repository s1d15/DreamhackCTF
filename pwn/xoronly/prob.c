#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

int main()
{
    char buf[0x100] = {0,};

    setvbuf(stdin, 0, 2, 0);
    setvbuf(stdout, 0, 2, 0);
    setvbuf(stderr, 0, 2, 0);

    puts("Welcome to the XOR-only encryption service!");
    puts("We will encrypt your data with a single byte key.");
    puts("Please enter your data");
    
    while(1)
    {
        printf("> ");

        for(int i=0;; i++)
        {
            char c = getchar();
            if(c == '\n')
            {
                buf[i] = 0;
                break;
            }
            if(!isalnum(c))
            {
                puts("Invalid character detected!");
                return 0;
            }
            buf[i] ^= c;
        }

        printf("Here is your encrypted data: ");
        puts(buf);
    }
}