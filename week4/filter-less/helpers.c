#include "helpers.h"

#include <math.h>
#include <stdlib.h>
#include <string.h>

static uint8_t channel(double value)
{
    return value >= 255 ? 255 : (uint8_t) round(value);
}

void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    for (int y = 0; y < height; y++)
    {
        for (int x = 0; x < width; x++)
        {
            RGBTRIPLE p = image[y][x];
            uint8_t gray = channel((p.rgbtRed + p.rgbtGreen + p.rgbtBlue) / 3.0);
            image[y][x] = (RGBTRIPLE) {gray, gray, gray};
        }
    }
}

void sepia(int height, int width, RGBTRIPLE image[height][width])
{
    for (int y = 0; y < height; y++)
    {
        for (int x = 0; x < width; x++)
        {
            RGBTRIPLE p = image[y][x];
            int r = p.rgbtRed, g = p.rgbtGreen, b = p.rgbtBlue;
            image[y][x] = (RGBTRIPLE) {
                channel(0.272 * r + 0.534 * g + 0.131 * b),
                channel(0.349 * r + 0.686 * g + 0.168 * b),
                channel(0.393 * r + 0.769 * g + 0.189 * b)
            };
        }
    }
}

void reflect(int height, int width, RGBTRIPLE image[height][width])
{
    for (int y = 0; y < height; y++)
    {
        for (int x = 0; x < width / 2; x++)
        {
            int opposite = width - 1 - x;
            RGBTRIPLE temporary = image[y][x];
            image[y][x] = image[y][opposite];
            image[y][opposite] = temporary;
        }
    }
}

void blur(int height, int width, RGBTRIPLE image[height][width])
{
    size_t size = sizeof *image * (size_t) height;
    RGBTRIPLE (*original)[width] = malloc(size);
    if (original == NULL)
    {
        return;
    }
    memcpy(original, image, size);

    for (int y = 0; y < height; y++)
    {
        for (int x = 0; x < width; x++)
        {
            int red = 0, green = 0, blue = 0, count = 0;
            for (int dy = -1; dy <= 1; dy++)
            {
                for (int dx = -1; dx <= 1; dx++)
                {
                    int row = y + dy, column = x + dx;
                    if (row >= 0 && row < height && column >= 0 && column < width)
                    {
                        RGBTRIPLE p = original[row][column];
                        red += p.rgbtRed;
                        green += p.rgbtGreen;
                        blue += p.rgbtBlue;
                        count++;
                    }
                }
            }
            image[y][x] = (RGBTRIPLE) {
                channel((double) blue / count), channel((double) green / count),
                channel((double) red / count)
            };
        }
    }
    free(original);
}
