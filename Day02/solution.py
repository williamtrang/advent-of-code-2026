def read_file(fp: str):
    '''
        Takes in a filepath fp, a single line file representing a waypoint program. Returns
        the line as a string.
    
        Args:
            fp (string): input filepath
        
        Returns:
            Program string
    '''

    with open(fp) as f:
        program = f.read()

    return program

def part_1(program: str):
    '''
    Day 2 part 1 of Advent of Code 2026. Calculate the distance moved
    by the robot with a defined program.

    Args:
        program (string): Program to move the robot
    
    Returns:
        total_distance (integer): Total distance moved by robot following the program
    '''

    pattern = 'roygbv'

    pos = {waypoint: i for i, waypoint in enumerate(pattern)}

    total_distance = 0
    prev_pos = 0 # starting position of 'r'

    for waypoint in program:
        new_pos = pos[waypoint]

        # if new_pos is greater than prev_pos, we are moving within a single pattern
        if new_pos > prev_pos:
            total_distance += (new_pos - prev_pos)
        
        # len(pattern) - prev_pos is the distance to the end of the pattern, + new_pos is
        # the position of the waypoint in the next pattern
        else:
            total_distance += len(pattern) - prev_pos + new_pos 

        prev_pos = new_pos

    return total_distance

def part_2(program: str):
    '''
    Day 2 part 2 of Advent of Code 2026. Given a program, return the
    distance moved by the robot if the program is rearranged for maximum distance

    Args:
        program (string): Program to move the robot
    
    Returns:
        (integer): Total distance moved by robot after rearrangement
    '''

    count = {}

    for waypoint in program:
        count[waypoint] = count.get(waypoint, 0) + 1

    # Pattern for greatest distances between waypoints. Greatest distance between two waypoints is the length
    # of the pattern (6), so group the same waypoints together. r is first because r is the starting position,
    # other positions in the pattern are determined by greatest distance between two different waypoints
    # (the previous waypoint type in the pattern)
    pattern = 'rvbgyo'
    new_program = ''
    
    for waypoint in pattern:
        new_program += count.get(waypoint, 0) * waypoint

    return part_1(new_program)

if __name__ == '__main__':
    fp = 'tests/input.txt'

    # part 1 tests
    assert part_1('roygbv') == 11
    assert part_1('vbgyor') == 30
    assert part_1('vvvvvv') == 35

    # part 2 tests
    assert part_2('rybryb') == 32
    assert part_2('vrvbvg') == 33
    assert part_2('groovyyoyo') == 55
    assert part_2('roygbvroygbvroygbv') == 103

    # secret outputs
    print(part_1(read_file(fp)))
    print(part_2(read_file(fp)))