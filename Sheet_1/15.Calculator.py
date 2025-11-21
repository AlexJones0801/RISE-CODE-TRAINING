# O. Calculator

expres = input()
if "+" in expres:
    A, B = expres.split("+")
    print(int(A) + int(B))
elif "-" in expres:
    A, B = expres.split("-")
    print(int(A) - int(B))
elif "*" in expres:
    A, B = expres.split("*")
    print(int(A) * int(B))
elif "/" in expres:
    A, B = expres.split("/")
    div = int(A) / int(B)
    print(int(div))
else:
    print("")
