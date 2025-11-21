# C. Next Alphabet

c = input()

unii = ord(c)

if unii >= 97 and unii <= 122:
    if unii == 122:
        print("a")
    else:
        print(chr(unii + 1))
