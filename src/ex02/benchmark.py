#!/usr/bin/python3

# Ok, I dont know what to write here

import timeit 
import sys

def loop(emails:list):
    arr = []
    for email in emails:
        if email.endswith("@gmail.com"):
            arr.append(email)

    return arr

def pythonic(emails:list):
    return [email for email in emails if email.endswith("@gmail.com")]

def map_way(emails:list):
    return list(map(lambda x: x if x.endswith("@gmail.com") else None, emails))

def filter_way(emails:list):
    return list(filter(lambda x: x.endswith("@gmail.com"), emails))

if __name__ == "__main__":
    base_emails = ["john@gmail.com", "james@gmail.com", "alice@yahoo.com", 
                "anna@live.com", "philipp@gmail.com"]
    emails = base_emails * 5

    function_name = sys.argv[1]
    iterations = int(sys.argv[2])
    
    if function_name == "loop":
        a = timeit.timeit(lambda: loop(emails), number = iterations)
    elif function_name == "list_comprehension":
        a = timeit.timeit(lambda: pythonic(emails), number = iterations)
    elif function_name == "map":
        a = timeit.timeit(lambda: map_way(emails), number = iterations)
    elif function_name == "filter":
        a = timeit.timeit(lambda: filter_way(emails), number = iterations)
    else:
        a = "Wrong function name!"

    print(a)


