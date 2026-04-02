#!/usr/bin/python3

# I am not in a good mood right now -_-

import timeit 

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


if __name__ == "__main__":
    base_emails = ["john@gmail.com", "james@gmail.com", "alice@yahoo.com", 
                "anna@live.com", "philipp@gmail.com"]
    emails = base_emails * 5

    iterations = int(9e7)
    a = timeit.timeit(lambda: loop(emails), number = iterations)
    b = timeit.timeit(lambda: pythonic(emails), number = iterations)
    c = timeit.timeit(lambda: map_way(emails), number = iterations)

    if a < b and a < c:
        print("It is better to use a loop")
    elif c < b and c < a:
        print("It is better to use a map")
    else:
        print("It is better to use a list comprehension")

    x = [a, b, c]
    x.sort()
    print(f"{x[0]} vs {x[1]} vs {x[2]}")


