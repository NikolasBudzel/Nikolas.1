import sys

text = sys.stdin.read()
words = text.split()


if "kod:" in words:
    idx = words.index("kod:")
    plsmenko = words[idx + 1]
    print(plsmenko)
