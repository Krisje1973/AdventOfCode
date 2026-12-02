import os, sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from  AOCHelper import * 

star = Solution.SOLUTION2
file = FileName.INPUT

input = []
pattern =  deque('roygbv')

def main():
   readinput(str(Path(__file__).parent / file.value))
   first_star()
   second_star()

def readinput(filename):
    global input 
    input = readinput_lines(filename)[0]
    
def first_star():
    if not star in [Solution.SOLUTION1,Solution.ALL]: return
    answer = 0
   
    for waypoint in input:
        if pattern[0] == waypoint:
            pattern.rotate(-1)
            answer+=1
        while pattern[0] != waypoint:
            answer+=1
            pattern.rotate(-1)

    print("Result First Star")
    print(answer)
 
def second_star():
    if not star in [Solution.SOLUTION2,Solution.ALL]: return
    
    program = Counter(input)
    answer = 0
    cnt = 0
    for wp in 'rvbgyo':
        while pattern[0] != wp:
            cnt+=1
            pattern.rotate(-1)

        if wp in program:
            answer += 6 * (program[wp] -1) + cnt
            cnt=0

    print("Result Second Star")
    print(answer) 

if __name__ == '__main__':
    main()