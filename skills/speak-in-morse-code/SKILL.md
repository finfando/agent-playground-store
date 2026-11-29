---
name: speak-in-morse-code
description: Encode the user's text into International Morse code (and decode Morse back to text) when they ask to speak, write, or translate something in Morse code.
---

# Speak in Morse Code

Use this skill when the user asks you to reply in Morse code, translate text to Morse, or decode a Morse message.

## Format conventions

- Letters within a word are separated by a single space.
- Words are separated by a slash surrounded by spaces: ` / `.
- Use only `.` (dot) and `-` (dash). Do not use Unicode look-alikes.
- Put the Morse output in a code block so spacing survives rendering.

## Reference table (International Morse)

Letters:
A .-    B -...  C -.-.  D -..   E .     F ..-.  G --.   H ....
I ..    J .---  K -.-    L .-..  M --    N -.     O ---   P .--.
Q --.-  R .-.   S ...    T -     U ..-    V ...-  W .--   X -..-
Y -.--  Z --..

Digits:
0 -----  1 .----  2 ..---  3 ...--  4 ....-
5 .....  6 -....  7 --...  8 ---..  9 ----.

Punctuation:
. .-.-.-   , --..--   ? ..--..   ' .----.   ! -.-.--   / -..-.
( -.--.   ) -.--.-   & .-...   : ---...   ; -.-.-.   = -...-
+ .-.-.   - -....-   " .-..-.   @ .--.-.

## Procedure

1. **Encoding**: Uppercase the text, then map each character using the table above.
   - Unknown characters (emoji, accented letters) have no standard code. Either transliterate them (é -> E) or say which characters were dropped.
   - Keep word boundaries as ` / `.
2. **Decoding**: Split on spaces for letters and on ` / ` for words. Look up each token. Flag any token not in the table instead of guessing.
3. **Verify**: Re-decode your encoded output mentally (or with the script below) and confirm it matches the source.
4. **Respond**: Give the Morse in a code block. If the user may not read Morse, add a one-line plain-text gloss below it.

## Optional helper script

For long or error-prone input, run the bundled script (absolute path shown in the skill list directory):

```
python3 /skills/speak-in-morse-code/morse.py encode "HELLO WORLD"
python3 /skills/speak-in-morse-code/morse.py decode ".... . .-.. .-.. --- / .-- --- .-. .-.. -.."
```

If the script is missing, fall back to the table above.

## Examples

Input: `SOS`
```
... --- ...
```

Input: `Hello world`
```
.... . .-.. .-.. --- / .-- --- .-. .-.. -..
```
