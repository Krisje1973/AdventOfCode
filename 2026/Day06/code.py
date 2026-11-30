import os, sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from  AOCHelper import * 

star = Solution.ALL
file = FileName.INPUT_EX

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
   
    print("Result First Star")
    print(answer)
 
def second_star():
    if not star in [Solution.SOLUTION2,Solution.ALL]: return
    answer = 0

    print("Result Second Star")
    print(answer) 

if __name__ == '__main__':
    main()