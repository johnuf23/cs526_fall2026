'''
Problem 1
'''

import sys

data = sys.stdin.buffer.read().split()
rows = int(data[0])
cols = int(data[1])

#surround grid with border

W = cols + 2        #
BIG = 1 << 32       # border altitude: never lower than a real cell, 32 bit integers
alt = [BIG] * ((rows + 2) * W)

pos = 2
for r in range(1, rows + 1):
    base = r * W + 1
    #write real cells into grid with border
    alt[base:base + cols] = map(int, data[pos:pos + cols])
    pos += cols

# indices of all real cells from lowest altitude to highest
cells = [r * W + c for r in range(1, rows + 1) for c in range(1, cols + 1)]
cells.sort(key=alt.__getitem__)

offsets = (-W - 1, -W, -W + 1, -1, 1, W - 1, W, W + 1)   # the 8 neighbors
dp = [0] * len(alt)
answer = 0

for c in cells:
    a = alt[c]
    best = 0
    for o in offsets:
        nb = c + o
        if alt[nb] < a:
            d = dp[nb] + 1
            if d > best:
                best = d
    dp[c] = best
    if best > answer:
        answer = best

print(answer)