# Final Exam Readme - John Ficek METCS 526

All example inputs are in the executions folder, with the naming convention: problem_numberrange.png

## Problem 1:

### Algorithm & Optimization:
My solution treats every cell as a node in a graph, and there is a directed edge from a cell to each of its (up to) eight neighbors that has a strictly lower altitude. The edges are implied by comparing altitudes, so checking whether a neighbor is lower is the same as checking whether an edge exists.

Since every edge goes strictly downhill, you can never return to a cell you have already visited, so the graph has no cycles. That means the longest ski run is just the longest path in a DAG, which dynamic programming handles well. I define dp[c] as the number of steps in the longest run that starts at cell c. A cell's run can only continue into a lower neighbor, so dp[c] = 1 + the max dp of its lower neighbors, or 0 if it has none (it is a local minimum). The answer is the largest dp value over all cells.

In regards to the order of processing cells, dp[c] depends on the dp values of lower neighbors, so those need to be computed first. If I sort all the cells by altitude from lowest to highest and process them in that order, every cell I look at already has its lower neighbors finished. This is a topological ordering of the graph, since every edge points from a higher cell to a lower one. Cells with equal altitude have no edge between them, so it doesn't matter how ties are ordered. This avoids recursion and memoization, which would hit Python's recursion limit on a 1000 x 1000 grid.

To make the neighbor checks fast, I store the grid as one flat list instead of a list of lists, so a cell is just a single integer index (row * W + col). I also surround the grid with a border of BIG values, where W = cols + 2 is the padded row width. Because the DP only moves to strictly lower altitudes and BIG (2^32) is larger than any real altitude, a border cell is never chosen as a neighbor, so I don't need any bounds checks. The eight neighbors are then just fixed offsets from the current index (-W-1, -W, -W+1, -1, +1, W-1, W, W+1).

Since dp counts steps and not cells, the lowest cells start at 0, and the answer is already the path length (cells minus one) that the problem asks for.


### How to Run:
Download all files from /Final onto your machine, open the command prompt, and call any of the following commands:

python3 problem1.py < inputs/ski_input1.txt
python3 problem1.py < inputs/ski_input2.txt
python3 problem1.py < inputs/ski_input3.txt
python3 problem1.py < inputs/ski_input4.txt
python3 problem1.py < inputs/ski_input5.txt
python3 problem1.py < inputs/ski_input6.txt
python3 problem1.py < inputs/ski_input7.txt
python3 problem1.py < inputs/ski_input8.txt


## Problem 2:

### Algorithm & Optimization:
My solution uses a max heap for finding the greatest value amongst the unfixed cracks each iteration, rather than using something like max(), which is too slow.

Inside the main while loop, I first check if there are no active cracks (heap is empty) and the first value is greater than the current time. If so, I can take the gap, multiply it by the drain_per_time, and subtract that from the flood total. This makes it especially easy to handle cases like flood_11.txt, where there is a gigantic gap.

Otherwise, I add all the cracks values that appear at the current_time. I add the "key", which is the difference between that crack's flood amount and its arrival time, to the heap, and keep track of the active sum of all those values. When I push to the heap, the max value is at the top, and I can access it in constant time. It only makes sense to remove the crack with the highest value each time, since we can only remove one crack per iteration and this will lead to the highest chance of decreasing the current flood amount.

The pop() function returns the top of the heap, so we remove that from our active flood total sum_keys. Now, since we need to increase every amount by 1, instead of iterating through each value and adding 1, we can make the active_sum of all cracks equal to the sum_keys + (length of the heap * current time), since all values will increase by the same amount. This can be done in constant time instead of O(n).

Lastly, we simply check if the flood_total is at or past the threshold and exit early if so.


### How to Run:
Download all files from /Final onto your machine, open the command prompt, and call any of the following commands:

python3 problem2.py < inputs/flood_1.txt
python3 problem2.py < inputs/flood_2.txt
python3 problem2.py < inputs/flood_3.txt
python3 problem2.py < inputs/flood_4.txt
python3 problem2.py < inputs/flood_5.txt
python3 problem2.py < inputs/flood_6.txt
python3 problem2.py < inputs/flood_7.txt
python3 problem2.py < inputs/flood_8.txt
python3 problem2.py < inputs/flood_9.txt
python3 problem2.py < inputs/flood_10.txt
python3 problem2.py < inputs/flood_11.txt
python3 problem2.py < inputs/flood_12.txt


## Problem 3:

### Algorithm:
The heart of my kruskal's algorithm is: look at the trail edges from cheapest to most expensive and keep a trail only if it connects two locations that are not already connected to each other. An MST on n locations always has exactly n - 1 trails, so once I have chosen that many I can stop early instead of looking at the remaining edges, therefore this is a greedy algorithm.

For the disjoint set structure, every location starts in its own group, and each group is stored as a tree where the root is the group's identity. The find(x) method follows parent pointers up to the root, so two locations are already connected exactly when find() returns the same root for both. union(a, b) finds the roots of both locations. If the roots are the same, the two locations are already connected, so adding this trail would close a cycle, and union returns False and the trail is skipped. If the roots are different, it merges the two groups by attaching one root under the other and returns True, and the trail is added to the answer. Because union returns True or False, it doubles as the cycle check, so Kruskal's doesn't need a separate function.

I used two optimizations so find and union stay close to constant time. The first is path compression: during find(), every node on the path is pointed directly at the root, so later lookups for those nodes are a single step. The second is union by rank: rank is an upper bound on the height of a tree, and when merging I always attach the shorter tree under the taller one, which keeps the trees from turning into long chains. The rank only increases when two trees of equal rank are merged.

If the loop finishes and I have fewer than n - 1 trails, then at least two groups were never joined by any trail, so no spanning tree exists and the program prints "Cannot connect all sites". A single location needs 0 trails, so it correctly returns a cost of 0.


### How to Run:
Download all files from /Final onto your machine, open the command prompt, and call any of the following commands:

python3 problem3.py < inputs/park_input1.txt
python3 problem3.py < inputs/park_input2.txt
python3 problem3.py < inputs/park_input3.txt
python3 problem3.py < inputs/park_input4.txt
python3 problem3.py < inputs/park_input5.txt
python3 problem3.py < inputs/park_input6.txt
python3 problem3.py < inputs/park_input7.txt
python3 problem3.py < inputs/park_input8.txt
