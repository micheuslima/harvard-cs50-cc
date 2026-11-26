#include "dictionary.h"

#include <ctype.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { BUCKETS = 65521 };

typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
} node;

static node *table[BUCKETS];
static unsigned int words;

unsigned int hash(const char *word)
{
    uint32_t value = UINT32_C(2166136261);
    while (*word)
    {
        value ^= (uint32_t) tolower((unsigned char) *word++);
        value *= UINT32_C(16777619);
    }
    return value % BUCKETS;
}

bool check(const char *word)
{
    for (const node *entry = table[hash(word)]; entry; entry = entry->next)
    {
        const char *query = word;
        const char *stored = entry->word;
        while (*stored && tolower((unsigned char) *query) == *stored)
        {
            stored++;
            query++;
        }
        if (*query == '\0' && *stored == '\0')
        {
            return true;
        }
    }
    return false;
}

bool load(const char *dictionary)
{
    unload();
    FILE *file = fopen(dictionary, "r");
    if (!file)
    {
        return false;
    }
    char line[LENGTH + 3];
    bool success = true;
    while (fgets(line, sizeof line, file))
    {
        size_t length = strcspn(line, "\r\n");
        if (length > LENGTH)
        {
            success = false;
            break;
        }
        if (length == 0)
        {
            continue;
        }
        node *entry = malloc(sizeof *entry);
        if (!entry)
        {
            success = false;
            break;
        }
        for (size_t i = 0; i < length; i++)
        {
            entry->word[i] = (char) tolower((unsigned char) line[i]);
        }
        entry->word[length] = '\0';
        unsigned int bucket = hash(entry->word);
        entry->next = table[bucket];
        table[bucket] = entry;
        words++;
    }
    success = success && !ferror(file);
    fclose(file);
    if (!success)
    {
        unload();
    }
    return success;
}

unsigned int size(void)
{
    return words;
}

bool unload(void)
{
    for (size_t i = 0; i < BUCKETS; i++)
    {
        while (table[i])
        {
            node *next = table[i]->next;
            free(table[i]);
            table[i] = next;
        }
    }
    words = 0;
    return true;
}
