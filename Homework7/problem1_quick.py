'''
Problem 1: Quick Sort
'''

import sys

numbers = []

for line in sys.stdin:
    numbers.append(int(line.strip()))


def quick_sort(a, lo, hi):
    if lo >= hi: return

    pivot = a[hi]
    j = lo

    for i in range(lo, hi):
        if a[i] <= pivot:
            a[i], a[j] = a[j], a[i] #swap
            j+=1
    a[hi], a[j] = a[j], a[hi]

    quick_sort(a, lo, j-1)
    quick_sort(a, j+1, hi)

    return a


print("Original Input: ", numbers)
print("Quick-Sorted Output: ", quick_sort(numbers, 0, len(numbers) - 1))