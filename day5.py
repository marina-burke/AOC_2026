import logging
from itertools import product
from math import floor

from aocd import get_data

logger = logging.getLogger(__name__)

def append(input: int, val: int) -> int:
    logger.debug(f"Command: append | input {input} | val {val} | return {int(str(input) + str(val))}")
    return int(str(input) + str(val))

def multiply(input: int, val: int) -> int:
    logger.debug(f"Command: multiple | input {input} | val {val} | return {input * val}")
    return input * val

def divide(input: int, val: int) -> int:
    logger.debug(f"Command: divide | input {input} | val {val} | return {floor(input / val)}")
    return floor(input / val)

def replace_all(input: int, orig: int, replace: int) -> int:
    logger.debug(f"Command: replace | input {input} | replace {orig} with {replace} | return {int(str(input).replace(str(orig), str(replace)))}")
    return int(str(input).replace(str(orig), str(replace)))

def octal(input: int) -> int:
    octal_val = int(format(input, 'o'))
    logger.debug(f"Command: octal | input {input} | return {octal_val}")
 
    return octal_val

def backspace(input: int) -> int:
    backspace_val = "".join(list(str(input))[:-1])
    if backspace_val == "":
        logger.debug(f"Command: backspace | input {input} | return 0")
        return 0
    else:
        logger.debug(f"Command: backspace | input {input} | return {int(backspace_val)}")
        return int(backspace_val)

def route_buttons(input: int, command: str, max_length_flag: bool = False, max_length: int | None = None) -> int:
    if command.isdecimal():
        output = append(input, int(command))
    elif '*' in command:
        output = multiply(input, int(command.replace('*','')))
    elif '/' in command:
        output = divide(input, int(command.replace('/','')))
    elif '>' in command:
        split_string_list = command.split('->')
        output = replace_all(input, int(split_string_list[0]), int(split_string_list[1]))
    elif command == 'oct':
        output = octal(input)
    elif command == 'bksp':
        output = backspace(input)
    else:
        raise ValueError(f"{command} is not a valid command.")
    
    if max_length_flag and len(str(output)) > max_length:
        logger.debug(f"{output} exceeded {max_length} characters - returning {input}.")
        output = input

    return output

def get_possible_combinations(data: str, max_buttons: int) -> list:

    # get all possible button combinations
    buttons = [x[1:-1] for x in data.split()]
    logger.debug(f"Buttons: {buttons}")

    button_combinations = []
    for i in range(1,max_buttons+1):
        first_items = [x for x in buttons if ((x.isdecimal()) | ('0->' in x))]

        # First position from first_items; remaining (length - 1) positions from all_items
        result = list(product(first_items, *[buttons] * (i - 1)))
        button_combinations.extend(result)

    logger.debug(f"{len(button_combinations)} viable button combinations found.")

    return button_combinations

def part1(day: int, max_buttons: int, debug: bool = False) -> int:
    
    # set logging
    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    data = get_data(day=day, year=2026)

    combos_to_test = get_possible_combinations(data, max_buttons)

    # loop through all options and keep a set of possible final values
    possible_outputs = {0}
    for combo in combos_to_test:
        logger.debug(f"Combo: {combo}")
        input_val = 0
        for command in combo:
            input_val = route_buttons(input_val, command)
        possible_outputs.add(input_val)
        logger.debug(f"Final value: {input_val}")
    
    logger.debug(f"Possible values: {sorted(possible_outputs)}")
    return sum(possible_outputs)

def solve_machine(buttons):
  seen = {0}

  while True:
    updated = set(seen)

    for num in seen:
      for btn in buttons:
        nxt =route_buttons(num, btn, True, 4)
        # Ensure the result stays within the 4-digit display limit
        if 0 <= nxt <= 9999:
          updated.add(nxt)

    # Stop when a full pass discovers no new numbers
    if len(updated) == len(seen):
      break

    seen = updated

  return seen

def part2(day: int, debug: bool = False) -> int:
    
    # set logging
    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    data = get_data(day=day, year=2026)
    buttons = [x[1:-1] for x in data.split()]
    logger.debug(f"Buttons: {buttons}")

    possible_outputs = solve_machine(buttons)

    logger.debug(f"Possible values: {sorted(possible_outputs)}")
    return sum(possible_outputs)


if __name__ == "__main__":
    part1_solution = part1(day=5, max_buttons=3, debug=False)
    logger.info(f"*** Part 1 Solution: {part1_solution} ***")

    part2_solution = part2(day=5, debug=False)
    logger.info(f"*** Part 2 Solution: {part2_solution} ***")