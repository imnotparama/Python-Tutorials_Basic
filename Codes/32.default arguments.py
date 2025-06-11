# default arguments = a default for certain parameters 
#                     default is used when that argument is omitted
#                     make your function more flexible , reduces # of arguments
#                     1. positional,2. DEFAULT,3.keyword,4.arbitary

import time

def count(end,start = 0):
    for i in range(start, end+1):
        print(i)
        time.sleep(1)
    print("Done!!")
count(10)




