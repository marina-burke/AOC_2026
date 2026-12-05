import logging

from aocd import get_data

logger = logging.getLogger(__name__)

def test_barcode(barcode: list[str]) -> int:

    logger.debug(f"Barcode: {barcode}")
    for i in range(len(barcode)):
        for j in range(i):
            logger.debug(f"{barcode} - testing {j} {i} - {barcode[j::i]}")

            num_unique_values = len({x for x in barcode[j::i] if x !='?'})
            if num_unique_values > 1:
                logger.debug("FAIL")
                break
            elif j==(i-1):
                logger.debug(f"Incremented {i}")
                return i
    return len(barcode)

def part1(day: int, debug: bool = False) -> int:
    
    # set logging
    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    data = get_data(day=day, year=2026).splitlines()

    counter=0
    for line in data:
        barcode = list(line)
        counter += test_barcode(barcode)

    return counter

def part2(day: int, debug: bool = False) -> int:
    
    # set logging
    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    data = get_data(day=day, year=2026).replace("\n", "")
    logger.debug(f"{data}")

    counter=0
    barcode = list(data)
    counter += test_barcode(barcode)

    return counter


if __name__ == "__main__":
    part1_solution = part1(day=4, debug=False)
    logger.info(f"*** Part 1 Solution: {part1_solution} ***")

    part2_solution = part2(day=4, debug=False)
    logger.info(f"*** Part 2 Solution: {part2_solution} ***")