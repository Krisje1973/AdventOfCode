import os, sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from  AOCHelper import * 

star = Solution.ALL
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

    #8624 to high
    #8064
    d = defaultdict(int)    
    for line in set(input):
        d[line] = getPatternLength(line)

    for line in input:
        answer+=d[line]

    print("Result First Star")
    print(answer)

def second_star():
    if not star in [Solution.SOLUTION2,Solution.ALL]: return
    answer = 0
    barcode = ""
    for line in input:
        barcode += line

    answer = getPatternLength(barcode)
    print("Result Second Star")
    print(answer) 

def getPatternLength(s : str) -> int:
    for period in range(1, len(s) + 1):
        pattern = [None] * period
        for i, color in enumerate(s):
            if color == '?':
                continue

            pos = i % period
            if pattern[pos] is None:
                pattern[pos] = color
            elif pattern[pos] != color:
                break
        else:
            return period

    return 1

if __name__ == '__main__':
    main()