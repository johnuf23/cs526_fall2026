'''
Problem 2: Flood
'''

import sys

no_of_cracks = int(sys.stdin.readline())
threshold = int(sys.stdin.readline())
drain_per_time = int(sys.stdin.readline())

cracks = [] # tuples


for line in sys.stdin:
    key, value = line.split()
    cracks.append((int(key), int(value)))


print(f"no_of_cracks: {no_of_cracks} threshold: {threshold} drain per time: {drain_per_time}")
print(cracks)


current_time = 0

# check all cracks that have key = current_time
while current_time < no_of_cracks + 1:
    print("current time: ", current_time)
    for key, value in cracks:
        if key == current_time:
            print(key, value)
    current_time+=1