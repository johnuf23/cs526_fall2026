'''
Problem 1: Insertion Sort
'''

import sys

numbers = []

for line in sys.stdin:
    numbers.append(int(line.strip()))


def insertion(a):

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key

    return a


print("Original Input: ", numbers)
print("Insertion-Sorted Output: ", insertion(numbers))
