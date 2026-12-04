import os, sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from  AOCHelper import * 

star = Solution.SOLUTION1
file = FileName.INPUT

input = []
def main():
   readinput(str(Path(__file__).parent / file.value))
   first_star()
   second_star()

def readinput(filename):
    global input 
    input = readinput_lines(filename)
   
def first_star():
    if not star in [Solution.SOLUTION1,Solution.ALL]: return
    answer = 0
    coords = sorted([(r, c) for r, line in enumerate(input) for c, char in enumerate(line) if char == "#"])

    coords = [(x, y) for y, line in enumerate(input) for x, char in enumerate(line) if char == "#"]
    for x1, y1 in coords:
        for x2, y2 in coords:
            if x2 > x1 and y2 > y1 and x2 - x1 == y2 - y1:
                if (x2, y1) in coords and (x1, y2) in coords:
                    answer += 1


    print("Result First Star")
    print(answer)    
 
def second_star():
    if not star in [Solution.SOLUTION2,Solution.ALL]: return
    answer = 0

    print("Result Second Star")
    print(answer) 

if __name__ == '__main__':
    main()