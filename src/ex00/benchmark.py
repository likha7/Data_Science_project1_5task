#!/usr/bin/python3

# What's on your mind?

import timeit 

def loop(emails:list):
    arr = []
    for email in emails:
        if email.endswith("@gmail.com"):
            arr.append(email)

    return arr

def pythonic(emails:list):
    return [email for email in emails if email.endswith("@gmail.com")]

if __name__ == "__main__":
    base_emails = ["john@gmail.com", "james@gmail.com", "alice@yahoo.com", 
                "anna@live.com", "philipp@gmail.com"]
    emails = base_emails * 5

    iterations = int(9e7)
    a = timeit.timeit(lambda: loop(emails), number = iterations)
    b = timeit.timeit(lambda: pythonic(emails), number = iterations)

    if a < b:
        print("It is better to use a loop")
    else:
        print("It is better to use a list comprehension")

    x = [a, b]
    x.sort()
    print(f"{x[0]} vs {x[1]}")

# do you think, really did I finish it? No, scroll down













































# yes I finished it :D
































# with Solikha <3
