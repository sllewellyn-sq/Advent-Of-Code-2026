from itertools import chain, product

file = 'data/day5.txt'

def oct(value:int) -> int:
    return int(format(value, 'o') )

def multi(value:int, co:int)-> int:
    return value*co

def divide(value, co)->int:
    return value // co

def bksp_int(value:int)->int:
    if value < 10: return 0
    return divide(value, 10)

def replace(value:int, old:int, new:int)->int:
    _value = str(value)
    _old = str(old)
    _new = str(new)
    return int(_value.replace(_old, _new))

def process_opperation(op:str, value:int)->int:
    if 'oct' in op:
        return oct(value)
    if "*" in op:
        x = op[1:]
        return multi(value, int(x))
    if '/' in op:
        x = op[1:]
        return divide(value, int(x))
    if '->' in op:
        old, new = op.split('->')
        return replace(value, int(old), int(new))
    if 'bksp' in op:
        return bksp_int(value=value)
    return int("".join([str(value), op]))


with open(file) as f:
    for line in f:
        operations = [t.strip('[]') for t in line.split()]

def part_1(operations:list):
    opperation_sets = list(chain.from_iterable(product(operations, repeat=r) for r in range(1, 4)))

    numbers = set() 
    for seq in opperation_sets:
        value = 0
        for op in seq:
            value = process_opperation(op, value)
        numbers.add(value)

    print(operations)
    print(sum(numbers))


def part_2(operations: list):
    """
    This method does actually build sequences.
    Instead it runs through every opperation and stores the output of the value after each op
    it runs through the list and if the resulting value is valid and added to the list to try all other possible ops.
    """
    numbers = set()                
    todo = [0]                     

    while todo:
        value = todo.pop()
        for op in operations:
            new_value = process_opperation(op, value)
            if new_value < 10_000 and new_value not in numbers:
                numbers.add(new_value)
                todo.append(new_value)

    print(operations)
    print(sum(numbers))

print(part_1(operations=operations))
print(part_2(operations=operations))