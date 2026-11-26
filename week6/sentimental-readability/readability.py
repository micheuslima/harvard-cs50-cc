from math import floor
from string import ascii_letters

text = input("Text: ")
words = len(text.split())
letters = sum(character in ascii_letters for character in text)
sentences = sum(character in ".!?" for character in text)
grade = floor((5.88 * letters - 29.6 * sentences) / words - 15.8 + 0.5) if words else 0

if grade < 1:
    print("Before Grade 1")
elif grade >= 16:
    print("Grade 16+")
else:
    print(f"Grade {grade}")
