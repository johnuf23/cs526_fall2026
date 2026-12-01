'''
Problem 1: Quick Sort
'''

import sys

numbers = []

for line in sys.stdin:
    numbers.append(int(line.strip()))

print("Original Input: ", numbers)


def get_max_digits(a):
    num = max(a)
    count = 0
    while num > 0:
        num //= 10
        count+=1
    return count


def prepare_radix():
    temp = 10 ** (get_max_digits(numbers))
    for i in range(len(numbers)):
        numbers[i] += temp
    return numbers


def radix_sort(a, d):
    for k in range(d):
        buckets = [[] for _ in range(10)]

        #sort into buckets based on digit
        for num in a:
            digit = (num // 10 ** k) % 10
            buckets[digit].append(num)

        #add all buckets into new list
        a = []
        for bucket in buckets:
            for num in bucket:
                a.append(num)
        
    return revert_format(a) 


def revert_format(a):
    subtract = 10 ** (get_max_digits(numbers) - 1)
    for i in range(len(a)):
        a[i] -= subtract
    return a

updated_array = prepare_radix()
max_digits = get_max_digits(numbers)
print("Radix-Sorted Output: ", radix_sort(updated_array, max_digits))