#!/usr/bin/python3

# Great, Great, Great!

import timeit 
import sys
from functools import reduce


def loop(n:int):
    summ = 0
    for i in range(1, n + 1):
        summ += i * i
    return summ
    

def reduce_way(n:int):
    return reduce(lambda x, y: x + y ** 2, range(1, n + 1))

if __name__ == "__main__":
    name = sys.argv[1]
    iterations = int(sys.argv[2])
    n = int(sys.argv[3])
    if name == "loop":
        print(timeit.timeit(lambda: loop(n), number = iterations))
    else:
        print(timeit.timeit(lambda: reduce_way(n), number = iterations))


