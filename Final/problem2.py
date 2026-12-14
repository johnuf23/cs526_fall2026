'''
Problem 2: Flood
'''

import sys

data = sys.stdin.buffer.read().split()  #read all at once
no_of_cracks = int(data[0])
threshold = int(data[1])
drain_per_time = int(data[2])

times = list(map(int, data[3::2]))
vals = list(map(int, data[4::2]))
m = min(len(times), len(vals))

#max-heap for finding greatest value
heap = []

def push(x):
    heap.append(x)
    i = len(heap) - 1
    while i > 0:
        p = (i - 1) >> 1        # equivalent to (i - 1) // 2
        if heap[p] >= x:        # parent already larger or equal
            break
        heap[i] = heap[p]       # pull smaller parent down into the hole
        i = p
    heap[i] = x


def pop():
    top = heap[0]   # the largest value is the root
    last = heap.pop()
    n = len(heap)
    if n:
        i = 0
        while True:
            c = 2 * i + 1
            if c >= n:
                break
            if c + 1 < n and heap[c + 1] > heap[c]:
                c += 1            # pick the LARGER child
            if heap[c] <= last:   # larger child isn't bigger than last
                break
            heap[i] = heap[c]     # pull the larger child up into the hole
            i = c
        heap[i] = last
    return top


sum_keys = 0      # sum of (value - arrival_time) for active cracks
peak = 0
flood_total = 0
current_time = 0
i = 0             # index of next unread crack

while i < m or heap:
    # nothing active. skip ahead, instead of iterating every time, size of gap * drain
    if not heap and times[i] > current_time:
        gap = times[i] - current_time
        flood_total = max(0, flood_total - drain_per_time * gap)
        current_time = times[i]

    # add all cracks that appear at current_time
    while i < m and times[i] == current_time:
        key = vals[i] - current_time
        push(key)
        sum_keys += key
        i += 1

    # remove the single highest crack
    if heap:
        sum_keys -= pop()

    # real sum of active cracks = keys + count * current_time
    active_sum = sum_keys + len(heap) * current_time

    flood_total = max(0, flood_total + active_sum - drain_per_time)
    if flood_total > peak:
        peak = flood_total

    if flood_total >= threshold:
        print("FLOOD")
        print("Current Time: ", current_time)
        print("Current flood: ", flood_total)
        sys.exit()

    current_time += 1

print("SAFE")
print(peak)