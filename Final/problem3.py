'''
Problem 3: Kruskal's
'''

import sys

def main():
    locations = sys.stdin.readline().split()
    edges = []

    for line in sys.stdin:
        parts = line.split()
        src, dest, weight = parts
        edges.append((int(weight), src, dest))

    cost, chosen = kruskals(locations, edges)

    if cost is None:
        print("Cannot connect all sites")
    else:
        print("Trails to pave:")
        for item in chosen:
            print(f"{item[0]} {item[1]} {item[2]}")
        print("Total cost: ", cost)
        
    


def kruskals(locations, edges):
    # edges: list of (weight, source, dest)
    ds = DisjointSet(locations)
    total_cost = 0
    chosen = []
    needed = max(len(locations) - 1, 0)

    for weight, src, dest in sorted(edges):   # shortest to longest
        if ds.union(src, dest):    #no cycle, keep this trail
            total_cost += weight
            chosen.append((src, dest, weight))
            if len(chosen) == len(locations) - 1: # MST complete
                break       

    if len(chosen) < needed:
        return None, None  
    
    return total_cost, chosen


class DisjointSet:
    def __init__(self, items):
        self.parent = {x: x for x in items}
        self.rank = {x: 0 for x in items}

    def find(self, x):
        # path compression: point nodes directly at the root
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:    # already connected, would form cycle
            return False 
        
        # union by rank. attach the shorter tree under the taller one
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True      # merged two different groups



if __name__ == "__main__":
    main()