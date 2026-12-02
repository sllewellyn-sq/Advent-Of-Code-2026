FILE = "data/day2.txt"
PATTERN="roygbv"
PATTERN_LEN = len(PATTERN)

def open_file(file:str)->str:
    with open(file,"r", encoding="utf-8") as f:
        text = f.read().strip()

    return str(text)

text = open_file(FILE)

def reorder(text:str)->str:
    ret = text[0]*text.count(text[0])
    _PAT = PATTERN[1:]
    for i in _PAT[::-1]:
        num = text.count(i)
        ret += i*num
    return ret

previous = "r"
test = "vvvvvv"
count = 0

reordered = reorder(text)
print(reordered)
for i in reorder(text):
    previous_pos = PATTERN.index(previous)
    current_pos = PATTERN.index(i)
    steps = (current_pos - previous_pos) % PATTERN_LEN
    if steps == 0: steps = PATTERN_LEN
    count += steps
    previous = i

print(count)
print(PATTERN[1::-1])

