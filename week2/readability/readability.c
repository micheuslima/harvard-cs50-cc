#include <cs50.h>
#include <ctype.h>
#include <math.h>
#include <stdbool.h>
#include <stdio.h>

int main(void)
{
    string text = get_string("Text: ");
    if (text == NULL)
    {
        return 1;
    }

    int letters = 0;
    int words = 0;
    int sentences = 0;
    bool in_word = false;

    for (int i = 0; text[i] != '\0'; i++)
    {
        unsigned char character = text[i];

        if (isalpha(character))
        {
            letters++;
        }

        if (isspace(character))
        {
            in_word = false;
        }
        else if (!in_word)
        {
            words++;
            in_word = true;
        }

        if (character == '.' || character == '!' || character == '?')
        {
            sentences++;
        }
    }

    if (words == 0)
    {
        puts("Before Grade 1");
        return 0;
    }

    double letters_per_100 = 100.0 * letters / words;
    double sentences_per_100 = 100.0 * sentences / words;
    int grade = (int) round(0.0588 * letters_per_100
                           - 0.296 * sentences_per_100 - 15.8);

    if (grade < 1)
    {
        puts("Before Grade 1");
    }
    else if (grade >= 16)
    {
        puts("Grade 16+");
    }
    else
    {
        printf("Grade %d\n", grade);
    }
}
