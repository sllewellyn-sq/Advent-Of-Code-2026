FILE = 'data/day4.txt'

with open(FILE) as f:
    data = [line.strip() for line in f.readlines()]

def min_repeat_len(s):
    for size in range(1, len(s) + 1):
        if all(len(set(s[j::size]) - {'?'}) <= 1 for j in range(size)):
            return size
    return len(s)

def loop_through_data(data:list)->int:

    return sum([min_repeat_len(line) for line in data])

print(loop_through_data(data=data))
print(min_repeat_len(''.join(data)))
