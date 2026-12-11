#include <cs50.h>
#include <ctype.h>
#include <stdio.h>

const int POINTS[] = {1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3,
                      1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10};

int score_word(string word);

int main(void)
{
    string first_word = get_string("Player 1: ");
    string second_word = get_string("Player 2: ");
    if (first_word == NULL || second_word == NULL)
    {
        return 1;
    }

    int first_score = score_word(first_word);
    int second_score = score_word(second_word);

    if (first_score > second_score)
    {
        puts("Player 1 wins!");
    }
    else if (second_score > first_score)
    {
        puts("Player 2 wins!");
    }
    else
    {
        puts("Tie!");
    }
}

int score_word(string word)
{
    int score = 0;

    for (int i = 0; word[i] != '\0'; i++)
    {
        int letter = toupper((unsigned char) word[i]);
        if (letter >= 'A' && letter <= 'Z')
        {
            score += POINTS[letter - 'A'];
        }
    }

    return score;
}
