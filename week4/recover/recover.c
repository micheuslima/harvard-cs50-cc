#include <stdint.h>
#include <stdio.h>

int main(int argc, char *argv[])
{
    if (argc != 2)
    {
        fprintf(stderr, "Usage: ./recover IMAGE\n");
        return 1;
    }
    FILE *card = fopen(argv[1], "rb");
    if (card == NULL)
    {
        return 1;
    }

    uint8_t block[512];
    unsigned int number = 0;
    FILE *image = NULL;
    size_t bytes;
    int status = 0;
    while ((bytes = fread(block, 1, sizeof block, card)) != 0)
    {
        if (bytes >= 4 && block[0] == 0xff && block[1] == 0xd8
            && block[2] == 0xff && (block[3] & 0xf0) == 0xe0)
        {
            if (image && fclose(image) != 0)
            {
                image = NULL;
                status = 1;
                break;
            }
            char filename[32];
            snprintf(filename, sizeof filename, "%03u.jpg", number++);
            image = fopen(filename, "wb");
            if (image == NULL)
            {
                status = 1;
                break;
            }
        }
        if (image && fwrite(block, 1, bytes, image) != bytes)
        {
            status = 1;
            break;
        }
    }
    if (image)
    {
        status |= fclose(image) != 0;
    }
    status |= ferror(card) != 0;
    fclose(card);
    return status;
}
