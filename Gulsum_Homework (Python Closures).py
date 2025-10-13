# Exercise 143: Anagrams

word1 = input("Enter the first word: ")
word2 = input("Enter the second word: ")

word1 = word1.replace(" ", "").lower()
word2 = word2.replace(" ", "").lower()

if len(word1) != len(word2):
    print("They are not anagrams.")
else:
    if sorted(word1) == sorted(word2):
        print("They are anagrams.")
    else:
        print("They are not anagrams.")

# Exercise 104: Hexadecimal and Decimal Digits

def hex2int(h):
    h = h.upper()
    if '0' <= h <= '9':
        return int(h)
    elif 'A' <= h <= 'F':
        return 10 + ord(h) - ord('A')
    else:
        print("Error: not a valid hex digit.")
        exit()

def int2hex(n):
    if 0 <= n <= 9:
        return str(n)
    elif 10 <= n <= 15:
        return chr(ord('A') + n - 10)
    else:
        print("Error: number out of range.")
        exit()

h = input("Enter a hexadecimal digit: ")
print("Decimal value:", hex2int(h))

n = int(input("Enter an integer (0–15): "))
print("Hexadecimal value:", int2hex(n))

# Recursive Decimal to Binary

def dec_to_bin(n):
    if n == 0:
        return "0"
    elif n == 1:
        return "1"
    else:
        return dec_to_bin(n // 2) + str(n % 2)

num = int(input("Enter a non-negative integer: "))

if num < 0:
    print("Error: Please enter a non-negative integer.")
else:
    print("Binary:", dec_to_bin(num))

# Roman Numerals

def roman_to_int(s):
    if s == "":
        return 0

    values = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
              'C': 100, 'D': 500, 'M': 1000}

    if len(s) == 1:
        return values[s]

    if values[s[0]] < values[s[1]]:
        return (values[s[1]] - values[s[0]]) + roman_to_int(s[2:])
    else:
        return values[s[0]] + roman_to_int(s[1:])

roman = input("Enter a Roman numeral: ").upper()
print("Value:", roman_to_int(roman))



