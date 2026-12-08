def process_file(fp: str):
    '''
    Takes in a filepath fp, a list of numbers separated by newlines.
    Returns a list of unique numbers in the file sorted from lowest frequency to highest.

    Args:
        fp (string): input filepath
    
    Returns:
        Numbers in file sorted from least frequent to most
    '''

    count = {}
    with open(fp) as f:
        for line in f:
            num = int(line.strip())
            count[num] = count.get(num, 0) + 1

    return sorted(count, key=count.get)

def part_1(fp: str):
    '''
    Day 1 part 1 of Advent of Code 2026. Returns the product of
    the three most frequent numbers in the input file.

    Args:
        fp (string): input filepath
    
    Returns:
        Product of three most frequent numbers in input file
    '''

    processed = process_file(fp)
    prod = 1

    for id in processed[-3:]:
        prod *= id

    return prod

def part_2(fp: str):
    '''
    Day 1 part 2 of Advent of Code 2026. Returns the product of
    the three least frequent numbers in the input file.

    Args:
        fp (string): input filepath
    
    Returns:
        Product of three least frequent numbers in input file
    '''

    processed = process_file(fp)
    prod = 1

    for id in processed[:3]:
        prod *= id

    return prod

if __name__ == '__main__':
    # filepaths
    fp = 'tests/input.txt'
    test_fp = 'tests/test_input.txt'

    # test outputs
    assert part_1(test_fp) == 186276
    assert part_2(test_fp) == 193050

    # get secret outputs
    print(part_1(fp))
    print(part_2(fp))