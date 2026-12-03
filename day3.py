from collections import defaultdict
from itertools import permutations

Coord = tuple[int, int]


def read_input(file_path:str) -> set[Coord]:
    """returns a set of points (x, y)"""
    with open(file_path) as f:
        return {
            (x,y)
            for x, line in enumerate(f)
            for y, item in enumerate(line)
            if item == '#'
        }


def part_1(trees: set[Coord])->int:
    """
    Find all permutations of a rows y coordinates
    Loop through each row, find the distance between each permutation
    Check to see if coords exist for each tree where row value is updated by dist
    """

    count = 0
    
    # key: x coord, value: list of y coords
    rows = defaultdict(list)
    for x, y in trees:
        rows[x].append(y)

    for x, y_coords in rows.items():
        for y_left, y_right in permutations(y_coords, 2):
            
            # avoid duplicates by ensuring order
            if y_left >= y_right:
                continue

            # get corrisponding x coord by distance
            _x = x + (y_right - y_left)

            # check if both coords are present in list of all trees
            if (_x, y_left) in trees and (_x, y_right) in trees:
                count += 1
    
    return count


def part_2(trees: set[Coord]) -> int:
    """
    Find all permutations of trees in the map
    """
    count = 0
    for (x_left, y_left), (x_right, y_right) in  permutations(trees, 2):
        

        # get distances between permutations
        dist_x, dist_y = x_right - x_left, y_right - y_left
        
        # we only want to capture all boxes within a 90deg rotation from a single point
        # we allow dist_y to be >= 0 to capture boxes where they share the same y value
        # dist_x has to be > to avoid duplication
        if dist_x <= 0 or dist_y < 0:
            continue

        # check if corrisponding trees exist
        _lower_left = (x_left - dist_y, y_left + dist_x)   
        _lower_right = (x_right - dist_y, y_right + dist_x)   
        if _lower_left in trees and _lower_right in trees:
            count += 1
    
    return count


FILE = "data/day3.txt"
trees = read_input(FILE)
print(part_1(trees))
print(part_2(trees))
