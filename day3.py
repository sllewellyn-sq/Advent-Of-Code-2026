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


def solver(trees: set[Coord], allow_rotation:bool) -> int:
    """
    Find all permutations of trees in the map
    """
    count = 0
    for (x_left, y_left), (x_right, y_right) in  permutations(trees, 2):
        

        # get distances between permutations
        dist_x, dist_y = x_right - x_left, y_right - y_left
        
        # check validity of permitation
        # dist_x shoulf always be > 0 to avoid duplicates
        if allow_rotation:
            # we only want to capture all boxes within a 90deg rotation from a single point
            # we allow dist_y to be >= 0 to capture boxes where they share the same y value
            if dist_x <= 0 or dist_y < 0:
                continue
        else:
            # No rotation means root trees will exist on same y axis
            if dist_x <= 0 or dist_y != 0:
                continue

        # check if corrisponding trees exist
        _lower_left = (x_left - dist_y, y_left + dist_x)   
        _lower_right = (x_right - dist_y, y_right + dist_x)   
        if _lower_left in trees and _lower_right in trees:
            count += 1
    
    return count



FILE = "data/day3.txt"
trees = read_input(FILE)
print(solver(trees, False)) # part 1
print(solver(trees, True)) # part 2
