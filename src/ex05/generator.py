#!/usr/bin/python3


# I am happy today, Idk why

import sys
import resource

def read_gen(filename):
    with open(filename, 'r') as f:
        for line in f:
            yield line

def main():
    if len(sys.argv) != 2:
        print("Usage: ./generator.py <filename>")
        return
    
    for line in read_gen(sys.argv[1]):
        pass
    
    usage = resource.getrusage(resource.RUSAGE_SELF)
    
    peak_memory = usage.ru_maxrss / (1024**3)
    total_time = usage.ru_utime + usage.ru_stime
    
    print(f"Peak Memory Usage = {peak_memory:.3f} GB")
    print(f"User Mode Time + System Mode Time = {total_time:.2f}s")
    

if __name__ == "__main__":
    main()