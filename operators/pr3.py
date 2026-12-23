ch = input().strip()
is_alpha = len(ch) == 1 and ("A" <= ch <= "Z" or "a" <= ch <= "z")
print("Alphabet" if is_alpha else "Not an alphabet")