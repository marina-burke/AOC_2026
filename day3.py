import logging

from aocd import get_data

logger = logging.getLogger(__name__)

def part1(day: int, debug: bool = False) -> int:
    
    # set logging
    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    data = get_data(day=day, year=2026).splitlines()

    # create list of lists of indices of trees
    tree_indices = []
    for row in data:
        current_row = [i for i, char in enumerate(row) if char == '#']
        tree_indices.append(current_row)
    logger.debug(f"Tree indices: {tree_indices}")

    # loop through each row, and check for matching indices indicating squares
    counter = 0
    for index_row, row in enumerate(tree_indices):

        # inspect each row, selecting two values to make up the top of the square
        logger.debug(f"Index: {index_row}, row {row}")
        for left_index in range(len(row)-1):
            for right_index in range(left_index+1,len(row)):
                logger.debug(f"Left index: {left_index}, Left item: {row[left_index]}")
                logger.debug(f"Right index: {right_index}, right item: {row[right_index]}")

                square_length = row[right_index] - row[left_index]

                # loop through each row below the current one to see if squares are possible
                for next_row in range(index_row+1, len(tree_indices)):
                    this_length = next_row - index_row

                    # requirements: same length on each side, values within list (indices) must match
                    if (this_length == square_length) and (row[left_index] in tree_indices[next_row]) and (row[right_index] in tree_indices[next_row]):
                        counter += 1
                        logger.debug(f"Square found: {row[left_index]} and {row[right_index]} in rows {index_row} and {next_row}")           
    
    return counter


if __name__ == "__main__":
    part1_solution = part1(day=3, debug=False)
    logger.info(f"*** Part 1 Solution: {part1_solution} squares ***")
