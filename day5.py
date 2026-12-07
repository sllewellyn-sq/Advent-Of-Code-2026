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


def part_1(operations: list):
    """
    Method doesn't actually indentify sequences
    Incstead it identifies all possible values
    then cpatures what the next value is when perfoming the next op up to 3 ops
    """
    numbers = set()                  # every distinct value reached in 1 to max_steps operations
    current = {0}                    # values reachable after the previous round

    for _ in range(3):
        current = {process_opperation(op, value) for value in current for op in operations}
        numbers |= current

    print(operations)
    print(sum(numbers))


def part_2(operations: list):
   
    numbers = set()                
    todo = [0]                     

    while todo:
        value = todo.pop()
        for op in operations:
            new_value = process_opperation(op, value)
            if new_value < 10_000 and new_value not in numbers:
                # we still check that the new_value not in set as
                # we've already identified the possible answers that can be produced
                numbers.add(new_value)
                todo.append(new_value)

    print(operations)
    print(sum(numbers))

print(part_1(operations=operations))
print(part_2(operations=operations))