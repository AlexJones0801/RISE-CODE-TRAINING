# Y. The last 2 digits

a, b, c, d = map(int, input().split())

mul = a * b * c * d

ldig = mul % 100

print(f"{ldig:02d}")
