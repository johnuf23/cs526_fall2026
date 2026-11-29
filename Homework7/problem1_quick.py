'''
Problem 1: Quick Sort
'''

import sys

numbers = []

for line in sys.stdin:
    numbers.append(int(line.strip()))


def partition(a, lo, hi):
    if lo >= hi: return

    pivot = a[hi]
    j = lo

    for i in range(lo, hi):
        if a[i] <= pivot:
            a[i], a[j] = a[j], a[i] #swap
            j+=1
    a[hi], a[j] = a[j], a[hi]

    partition(a, lo, j-1)
    partition(a, j+1, hi)

    return a


def quick_sort():
    return True

print("Original Input: ", numbers)
print("Quick-Sorted Output: ", partition(numbers, 0, len(numbers) - 1))