n, cpul, meml = map(int, input().split())

ans = "AC"
for _ in range(n):
    d, cpu, mem = map(int, input().split())
    if ans != "AC":
        continue
    if cpu > cpul:
        ans = "CLE"
    elif mem > meml:
        ans = "MLE"
    elif d != 0:
        ans = "WA"
print(ans)
