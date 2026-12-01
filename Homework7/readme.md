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

### Radix Sort:
For my radix sort, I used the method where you format each number by adding 10^(max value's total digits) to each number so that they would all have a leading 1, removing the need for placing leading zeros. I utilize 10 buckets because the items to sort are integers of base 10. I use three different helper functions - one to get the max digits of the largest value of the input, one to transform all the numbers in the input with leading 1s, and finally one to reverse them back to normal after the radix sort completes.

Algorithm:
For the radix_sort function, I take an input of an updated array (leading 1s) and the number of digits of the greatest value (d). Then I perform d number of passes, each time creating a new list of 10 empty buckets. Within each pass, I get the digit based on the current pass, so for example, on the first pass I want the last digit, so I divide the number by 10^0, and take the modulo 10 of that to get the ones digit. Then I append that number into the bucket of that digit value. On the second pass, each number is divided by 10^1, then modulo by 10 so we get the value of the tens digit, and so on until we've touched every possible digit. 

After each value in that pass is sorted into the buckets list, we take all those values and append them in order into a new empty list, which is what we sort from on the next pass (the same list "a").

This order is important to maintain stability. We need to add each new item to the next pass's list in the order it arrived, which the program will do since the .append method will add them in order. If we add them out of order, we might get a result where two values with the same digit in a certain place will not be ordered correctly, which might cause cascading problems on subsequent passes.


## How to Run:

Download each file in the Homework7 folder, navigate to that directory in your terminal, then run any of these commands:

python3 problem2.py < inputs/small.txt
python3 problem2.py < inputs/medium.txt
python3 problem2.py < inputs/large.txt



# Problem3:
data structures for mens prefs, womens rankings
current matches, and list of unmatched men

explain why final matching is stable

Since each man and woman needs to hold data on who their current match is, their preferences, etc. I decided to make each man and woman a class so I could easily reference this data.

### Data Structures Chosen:
For the men's preferences, I used a stack. This works because the men go down their preferences and never revisit the women since they cannot propose twice to the same woman. Once he tries the one on top of the stack (his current highest available choice), that woman is popped off the stack.

For the women's rankings, I used a dictionary to pair each man's name with a key that could easily be used as a numerical ranking.

For the current matches, each man/woman object holds a reference to their match, so I don't need a list of the matches.

For the unmatched men, I used a queue. The order of proposals does not matter, and to keep it simple visually, every time a man proposes he either leaves the queue entirely (if finds a match) or get booted to the end of the queue. If a man get usurped by a new proposer, he will also go to the end of the queue.

### Why the final output is stable
The final output is stable because the women can only trade up, and the men cannot propose to the same woman more than once. No proposer is ever rejected by a valid partner, so each proposer ends with the best-case scenario of the women who are still available.


Algorithm:
For the main algorithm, we get the man at the front of the unmatched_men queue and that man's top available choice from his personal stack. Then we perform the three checks:

1. If she is available, we simply match the two and set the woman's current ranking of her match to that man's key in her dictionary.

2. If she is matched but her current match's key is less than the man who is proposing, the old partner's match will be set to None and we send him to the back of the unmatched_men queue. Then we pair the new couple.

3. If neither of these apply, we just reject the proposer and he goes to the back of the queue.


How to Run:

Download each file in the Homework7 folder, navigate to that directory in your terminal, then run any of these commands:

python3 problem3.py < inputs/marriage_ten.txt
python3 problem3.py < inputs/marriage_hundred.txt
python3 problem3.py < inputs/marriage_thousand.txt
python3 problem3.py < inputs/badInput.txt