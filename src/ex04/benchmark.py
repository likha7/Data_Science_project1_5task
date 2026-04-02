#!/usr/bin/python3

# Solution is in the bottom 























































































































"""

Never gonna give you up
Never gonna let you down
Never gonna run around and desert you
Never gonna make you cry
Never gonna say goodbye
Never gonna tell a lie and hurt you

"""


# You rick rolled hah :D














import timeit 
import random
from collections import Counter 

def random_val():
    return [random.randint(0, 100) for i in range(int(1e6))]

def Counter_way(arr:list):
    return Counter(arr)

def loop_way(arr:list):
    dict = {}
    for i in arr:
        if i not in dict:
            dict[i] = 0
        dict[i] += 1

    return dict

def top_ten(count):
    return count.most_common(10)

def top_ten_loop(count):
    values = []
    for value in count.values():
        values.append(value)
    values.sort(reverse = True)

    arr = []
    for key, value in count.items():
        for target in values[:10]:
            if value == target:
                arr.append(key)

    return arr

if __name__ == "__main__":
    arr = random_val()
    iterations = 1000
    loop = timeit.timeit(lambda: loop_way(arr), number = iterations)
    counter = timeit.timeit(lambda: Counter_way(arr), number = iterations)
    count = Counter_way(arr)
    top10c = timeit.timeit(lambda: top_ten(count), number = iterations)
    count = loop_way(arr)
    top10l = timeit.timeit(lambda: top_ten_loop(count), number = iterations)

    print(f"my function: {loop}")
    print(f"Counter: {counter}")
    print(f"my top: {top10l}")
    print(f"Counter's top: {top10c}")





