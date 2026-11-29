Homework7 readme
John Ficek

# Problem1:

### Merge Sort:

Algorithm:
My merge sort algorithm works recursively with a base case of an array of size less than or equal to 1. First, we find the middle of the array and then recursively call merge_sort on each half. We store each array as left and right and call a merge function on both, which returns a sorted array of elements from both.

For example, in an array of size 10, once we recursively get down to an array of size 3, we split the array into a left side of size 1 and the right side of size 2. The left side is already sorted since it's just one element, and the right side can be sorted by comparing the values.

In the merge function, we create an empty array and start at the beginning of each partitioned array and compare values. We add the sorted values to this new array and return it once it is sorted. Once we've seen every element in either array, we can just add the remainder to the new array since that by definition will be already sorted.

Then the merge_sort function works its way back up recursively and merges each sorted pair of arrays until the original array is sorted.

### Quick Sort:

Algorithm:
My quick sort algorithm uses the last element pivot rule. The recursive function has a base case of when the "lo" is greater than or equal to the "hi". 

We start by setting the pivot to the last element. Then for each element in the array between the first and last element, we compare the element to the pivot, and if the value is less than or equal to the pivot, swap values. Then we put the pivot in its correct relative place in the array. At this point, all values to the left of the pivot will be lesser and all the values to the right will be greater, although potentiall still unsorted. Therefore, we can recursively call quick_sort on each half, with the starts and ends on either side of the pivot. 

### Insertion Sort:

Algorithm:
My insertion sort algorithm defines the key at each iteration and a j value of one less than the index of the key. Then while the value at index j is greater than the key, we swap those values, decrement the j index, and stop only when either the key is not less than a[j] or there are no more values to compare. Then, we place the key at its correct spot in the array. 

In other words, we shift each value to the right continuously until the get the index (minus 1) where they key should be, then we increment the index by 1 and place the key there. Once we iterate through every element, the array will be sorted.


## How to Run:

Download each file in the Homework7 folder, navigate to that directory in your terminal, then run any of these commands:

python3 problem1_merge.py < inputs/small.txt
python3 problem1_merge.py < inputs/medium.txt
python3 problem1_merge.py < inputs/large.txt
python3 problem1_quick.py < inputs/small.txt
python3 problem1_quick.py < inputs/medium.txt
python3 problem1_quick.py < inputs/large.txt
python3 problem1_insertion.py < inputs/small.txt
python3 problem1_insertion.py < inputs/medium.txt
python3 problem1_insertion.py < inputs/large.txt

# Problem2:

Introduction:


Algorithm:


Code & Interesting Aspects:


How to Run:



# Problem3:

Introduction:


Algorithm:


Code & Interesting Aspects:


How to Run: