import sys

lines = [l.strip() for l in sys.stdin if l.strip()]
grid = [l for l in lines if set(l) <= set(".*")]

R = len(grid)
C = len(grid[0])
count = 0

for r in range(R):
    for c in range(C):
        if grid[r][c] == "*":
            continue
        safe = True
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == "*":
                safe = False
                break
        if safe:
            count += 1

print(count)
