import os, sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from  AOCHelper import * 
from collections import Counter

star = Solution.SOLUTION2
file = FileName.INPUT

input = []
def main():
   readinput(str(Path(__file__).parent / file.value))
   first_star()
   second_star()

def readinput(filename):
    global input 
    input = list(map(int,readinput_lines(filename)))
    
def first_star():
    if not star in [Solution.SOLUTION1,Solution.ALL]: return
    answer = 1
    ids = Counter(input).most_common(3) 
    for id in ids:
        answer *= id[0]
    
    print("Result First Star")
    print(answer)
 
def second_star():
    if not star in [Solution.SOLUTION2,Solution.ALL]: return
    answer = 1
    ids = list(reversed(Counter(input).most_common()))
    for id in ids[0:3]:
        answer *= id[0]

    print("Result Second Star")
    print(answer) 

if __name__ == '__main__':
    main()