import csv
import sys

def longest_match(sequence, subsequence):
    longest = 0
    length = len(subsequence)
    for i in range(len(sequence)):
        count = 0
        while True:
            start = i + count * length
            end = start + length
            if sequence[start:end] == subsequence:
                count += 1
            else:
                break
        longest = max(longest, count)
    return longest

if len(sys.argv) != 3:
    print("Usage: python dna.py data.csv sequence.txt")
    sys.exit(1)

database = []
with open(sys.argv) as file:
    reader = csv.DictReader(file)
    strs = reader.fieldnames[1:]
    for row in reader:
        database.append(row)

with open(sys.argv) as file:
    dna = file.read()

counts = {}
for str in strs:
    counts[str] = longest_match(dna, str)

for person in database:
    match = True
    for str in strs:
        if int(person[str]) != counts[str]:
            match = False
            break
    if match:
        print(person["name"])
        sys.exit(0)

print("No match")
