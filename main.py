"""Best One Line of Python — make.fun bounty u-mfnakmal-best-one-line-of-python-04eb5875.

Writes the entry — a single line of Python — to /output/entry.txt.

The line: paste any JWT at the prompt and it prints the token's payload
claims as pretty JSON. A JWT is just three base64url segments joined by
dots; the middle one is the payload, and base64url strips its padding,
so the line restores it with + '==' before decoding. No website, no
secret, no dependencies — jwt.io in one line, straight from the stdlib.
"""

ENTRY = "print(__import__('json').dumps(__import__('json').loads(__import__('base64').urlsafe_b64decode(input().split('.')[1]+'==')),indent=2))"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(f"Wrote /output/entry.txt ({len(ENTRY)} characters, one line)")
