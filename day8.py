import logging

from aocd import get_data

logger = logging.getLogger(__name__)


def extract_inputs(input: list[str]) -> tuple:

    seed = input[0].split('Seed: ')[1].strip()
    password_start = int(input[1].split('Password start: ')[1].strip())
    password_length = int(input[2].split('Password length: ')[1].strip())

    return seed, password_start, password_length
    

def part1(day: int, debug: bool = False) -> dict:
    
    #set logging
    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    data = get_data(day=day, year=2026).splitlines()
    seed, password_start, password_length = extract_inputs(data)
    logger.debug(f"Seed: {seed}, Password start: {password_start}, Password length: {password_length}")

    extended_seed = list(seed)
    step = 1
    index = 0
    while len(extended_seed) < (password_start + password_length):
        append_value = extended_seed[index:(index + step)][::-1]
        extended_seed.extend(append_value)
        logger.debug(f"Step {step}: Appending {append_value[::-1]} to extended_seed.")

        step += 1
        index += 1
    
    password = ''.join(extended_seed[password_start-1:(password_start-1 + password_length)])
    return password


if __name__ == "__main__":
        password = part1(day=8, debug=True)
        logger.info(f"*** Part 1 Password: {password} ***")