#!/usr/bin/env python3
"""Encode text to International Morse code or decode Morse back to text.

Usage:
  morse.py encode "TEXT"
  morse.py decode ".... . .-.. .-.. --- / .-- --- .-. .-.. -.."
"""
import sys

MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "'": ".----.", "!": "-.-.--",
    "/": "-..-.", "(": "-.--.", ")": "-.--.-", "&": ".-...", ":": "---...",
    ";": "-.-.-.", "=": "-...-", "+": ".-.-.", "-": "-....-", '"': ".-..-.",
    "@": ".--.-.",
}
REVERSE = {v: k for k, v in MORSE.items()}


def encode(text: str) -> str:
    words = text.upper().split()
    out_words = []
    for word in words:
        letters = []
        for ch in word:
            if ch in MORSE:
                letters.append(MORSE[ch])
            else:
                letters.append(f"[?{ch}]")
        out_words.append(" ".join(letters))
    return " / ".join(out_words)


def decode(morse: str) -> str:
    out_words = []
    for word in morse.strip().split(" / "):
        chars = []
        for token in word.split():
            chars.append(REVERSE.get(token, f"[?{token}]"))
        out_words.append("".join(chars))
    return " ".join(out_words)


def main() -> int:
    if len(sys.argv) < 3 or sys.argv[1] not in ("encode", "decode"):
        print(__doc__)
        return 1
    payload = " ".join(sys.argv[2:])
    print(encode(payload) if sys.argv[1] == "encode" else decode(payload))
    return 0


if __name__ == "__main__":
    sys.exit(main())
