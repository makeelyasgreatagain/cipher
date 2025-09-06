import string
from collections import Counter

def shift_char(c, shift):
    if c.isalpha():
        alpha = string.ascii_lowercase if c.islower() else string.ascii_uppercase
        return alpha[(alpha.index(c) + shift) % 26]
    return c


def encode(text, shift):
    return "".join(shift_char(c, shift) for c in text)

def decode(text, shift):
    return encode(text, -shift)

ENGLISH_FREQ = "etaoinshrdlcumwfgypbvkjxqz"

def frequency_score(text):
    letters = [c.lower() for c in text if c.isalpha()]
    freq = Counter(letters)
    most_common = "".join([c for c, _ in freq.most_common()])
    return sum(c in ENGLISH_FREQ[:6] for c in most_common[:6])

def crack_cipher(text):
    best_shift, best_score, best_text = 0, -1, ""
    for shift in range(26):
        candidate = decode(text, shift)
        score = frequency_score(candidate)
        if score > best_score:
            best_shift, best_score, best_text = shift, score, candidate
    return best_shift, best_text

def main():
    while True:
        print("\n--- Cipher App ---")
        print("1. Encode")
        print("2. Decode")
        print("3. Crack")
        print("4. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            text = input("Enter text: ")
            shift = int(input("Enter shift: "))
            print("Encoded:", encode(text, shift))
        elif choice == "2":
            text = input("Enter text: ")
            shift = int(input("Enter shift: "))
            print("Decoded:", decode(text, shift))
        elif choice == "3":
            text = input("Enter text:")
            shift, result = crack_cipher(text)
            print(f"Best guess (shift {shift}: {result})")
        elif choice == "4":
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
