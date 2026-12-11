a, b = map(int, input().split())

carry = 0
found = False
while a > 0 or b > 0:
    s = a % 10 + b % 10 + carry
    carry = 1 if s >= 10 else 0
    if carry:
        found = True
    a //= 10
    b //= 10

print("YES" if found else "NO")
