#!/usr/bin/python3
import sys
import resource

def read_all(filename):
    with open(filename, 'r') as f:
        return f.readlines()

def main():
    if len(sys.argv) != 2:
        print("Usage: ./ordinary.py <filename>")
        return
    
    for line in read_all(sys.argv[1]):
        pass

    usage = resource.getrusage(resource.RUSAGE_SELF)
    
    peak_memory = usage.ru_maxrss / (1024**3)
    total_time = usage.ru_utime + usage.ru_stime
    
    print(f"Peak Memory Usage = {peak_memory:.3f} GB")
    print(f"User Mode Time + System Mode Time = {total_time:.2f}s")
    

if __name__ == "__main__":
    main()