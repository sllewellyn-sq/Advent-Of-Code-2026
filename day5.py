file = 'data/day5.txt'

def parse_operation(op: str):
    match op:
        case 'oct':
            return lambda v: int(format(v, 'o'))
        case 'bksp':
            return lambda v: v // 10
        case _ if op.startswith('*'):
            n = int(op[1:])
            return lambda v: v * n
        case _ if op.startswith('/'):
            n = int(op[1:])
            return lambda v: v // n
        case _ if '->' in op:
            old, new = op.split('->')
            return lambda v: int(str(v).replace(old, new))
        case _:  # a digit key: append it
            return lambda v: int(f'{v}{op}')

def part_1(operations: list):
    """
    Method doesn't actually indentify sequences
    Incstead it identifies all possible values
    then cpatures what the next value is when perfoming the next op up to 3 ops
    """
    funcs = [parse_operation(op) for op in operations]
    numbers = set() 
    current = {0}

    for _ in range(3):
        current = {func(value) for value in current for func in funcs}
        numbers |= current

    return sum(numbers)


def part_2(operations: list):
    funcs = [parse_operation(op) for op in operations]
    numbers = set()
    todo = [0]

    while todo:
        value = todo.pop()
        for func in funcs:
            new_value = func(value)
            if new_value < 10_000 and new_value not in numbers:
                numbers.add(new_value)
                todo.append(new_value)

    return sum(numbers)

with open(file) as f:
    for line in f:
        operations = [t.strip('[]') for t in line.split()]

print(part_1(operations=operations))
print(part_2(operations=operations))