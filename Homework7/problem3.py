'''
Problem 3: Stable Matching
'''
import sys

class Man():
    def __init__(self, name):
        self.name = name
        self.unproposed_stack = []
        self.match = None


class Woman():
    def __init__(self, name):
        self.name = name
        self.match = None
        self.ranking = []
        self.current_match_rank = None


def fail(msg):
    print("Invalid Input: " + msg)
    sys.exit(1)


lines = [l.split() for l in sys.stdin.read().splitlines() if l.strip()]

# error check 1: first non-blank line must be a single positive integer
try:
    if len(lines) == 0 or len(lines[0]) != 1:
        raise ValueError
    pairs = int(lines[0][0])    #number of pairs is n
    if pairs <= 0:
        raise ValueError
except ValueError:
    fail("the first line must be a single positive integer")

#names beginning at line 1
lines = lines[1:]

# error check 2: exactly 2n person lines
if len(lines) != 2 * pairs:
    fail(f"expected {2 * pairs} person lines, found {len(lines)}")


all_women = {}
all_men = [] #for printing original 
unmatched_men = [] #queue

men_names = set() #both these sets for detecting duplicates
women_names = set()


for i, people in enumerate(lines):
    # error check 3: a name may appear only once within its own group, fine if man and woman have same name
    names = women_names if i >= pairs else men_names
    if people[0] in names:
        fail(f"the name {people[0]} appears more than once")

    #initialize all women and men objects
    if i >= pairs:
        women_names.add(people[0])
        woman = Woman(people[0])
        woman.ranking = {name: rank for rank, name in enumerate(people[1:])}
        all_women[woman.name] = woman
    else:
        men_names.add(people[0])
        man = Man(people[0])
        man.unproposed_stack = people[:0:-1]
        all_men.append(man)
        unmatched_men.append(man)


# error check 4: every list is exactly the n people on the other side, once each
for man in all_men:
    if len(man.unproposed_stack) != pairs or set(man.unproposed_stack) != women_names:
        fail(f"{man.name}'s list must contain each of the {pairs} women exactly once")
for woman in all_women.values():
    if len(woman.ranking) != pairs or set(woman.ranking) != men_names:
        fail(f"{woman.name}'s list must contain each of the {pairs} men exactly once")


#stable matching algorithm
while len(unmatched_men) > 0:
    man = unmatched_men.pop(0)
    woman = all_women[man.unproposed_stack.pop()]   #tries proposing to top woman that he hasn't proposed to yet

    if woman.match is None:
        # 1. she is unmatched, pair them, set her match's rank
        woman.match = man
        man.match = woman
        woman.current_match_rank = woman.ranking[man.name]
    elif woman.ranking[man.name] < woman.current_match_rank:
        # 2. she is matched, but prefers new man over current match
        old = woman.match
        old.match = None
        #banish him to the back of the single's queue!
        unmatched_men.append(old)

        #pair new match
        woman.match = man
        man.match = woman
        woman.current_match_rank = woman.ranking[man.name]
    else:
        # 3. he is not good enough, send him to back of queue
        unmatched_men.append(man)


#sort by man's name for convenience
for man in sorted(all_men, key=lambda m: m.name):
    print(man.name, man.match.name)

