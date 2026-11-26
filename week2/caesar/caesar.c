#include <cs50.h>
#include <stdio.h>

char rotate(char character, int shift);

int main(int argc, string argv[])
{
    if (argc != 2 || argv[1][0] == '\0')
    {
        puts("Usage: ./caesar key");
        return 1;
    }

    int shift = 0;

    for (int i = 0; argv[1][i] != '\0'; i++)
    {
        char digit = argv[1][i];

        if (digit < '0' || digit > '9')
        {
            puts("Usage: ./caesar key");
            return 1;
        }

        shift = (shift * 10 + (digit - '0')) % 26;
    }

    string plaintext = get_string("plaintext: ");
    if (plaintext == NULL)
    {
        return 1;
    }

    printf("ciphertext: ");
    for (int i = 0; plaintext[i] != '\0'; i++)
    {
        putchar(rotate(plaintext[i], shift));
    }
    putchar('\n');
}

char rotate(char character, int shift)
{
    if (character >= 'A' && character <= 'Z')
    {
        return 'A' + (character - 'A' + shift) % 26;
    }

    if (character >= 'a' && character <= 'z')
    {
        return 'a' + (character - 'a' + shift) % 26;
    }

    return character;
}
