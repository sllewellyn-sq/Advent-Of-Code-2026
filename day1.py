FILE = "data/day1.txt"

def read_text(file:str)->list[str]:
    """read a text file and returns list of strs"""
    with open(file,'r') as f:
        ret = f.read().splitlines()
    return ret

def read_num(file:str)->list[int]:
    """read a text file and returns list of ints"""
    return [ int(i) for i in read_text(file)]
 
def count_nums(_list: list[int])->dict[int,int]:
    counts = {}

    for i in _list:
        counts[i] = counts.get(i,0) + 1

    return counts

def top_3(_dict:dict)->dict:
    return dict(sorted(
        _dict.items(), key= lambda x: x[1], reverse=True
        )[-3:])


numbers = read_num(FILE)

num_dict = count_nums(numbers)

top_3_keys = list(top_3(num_dict).keys())

ans = 1
for i in top_3_keys:
    ans *= i

print(ans)


