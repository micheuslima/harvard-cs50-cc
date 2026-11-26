import csv
import sys


def longest_match(sequence, motif):
    size = len(motif)
    longest = 0
    for offset in range(size):
        count = 0
        for index in range(offset, len(sequence) - size + 1, size):
            count = count + 1 if sequence.startswith(motif, index) else 0
            longest = max(longest, count)
    return longest


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python dna.py database.csv sequence.txt")

    with open(sys.argv[1], newline="", encoding="utf-8-sig") as database:
        reader = csv.DictReader(database)
        if not reader.fieldnames or len(reader.fieldnames) < 2:
            sys.exit("Invalid database header.")
        motifs = reader.fieldnames[1:]
        profiles = list(reader)

    with open(sys.argv[2], encoding="utf-8") as source:
        sequence = source.read().strip()

    counts = {motif: longest_match(sequence, motif) for motif in motifs}
    for profile in profiles:
        if all(int(profile[motif]) == counts[motif] for motif in motifs):
            print(profile[reader.fieldnames[0]])
            return
    print("No match")


if __name__ == "__main__":
    main()
