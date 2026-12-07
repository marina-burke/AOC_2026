import logging
import re

from aocd import get_data

logger = logging.getLogger(__name__)

def update_coordinate_dict(input: str, coordinate_dict: dict, direction_type: str) -> dict:
        
        if direction_type == 'between':
            match = re.search(r"(\w+) is between (\w+) and (\w+)", input)
            if match:
                id1, id2, id3 = match.groups()
                logger.debug(f"Type: {direction_type}, IDs: {id1}, {id2}, {id3}")
                # add IDs if not already in coordinate dictionary
                for var in [id1, id2, id3]:
                    if var not in coordinate_dict:
                        coordinate_dict[var] = None
                # check if IDs 2 and 3 have coordinates defined, if so, define ID1 as the midpoint of IDs 2 and 3
                if coordinate_dict[id2] is not None and coordinate_dict[id3] is not None:
                    logger.debug(f"Coordinates can be defined for {id1} based on {coordinate_dict[id2]} and {coordinate_dict[id3]}.")
                    coordinate_dict[id1] = (int((coordinate_dict[id2][0] + coordinate_dict[id3][0]) / 2), int((coordinate_dict[id2][1] + coordinate_dict[id3][1]) / 2))
                else:
                    logger.debug(f"Coordinates not yet defined for both reference ids {id2} and {id3}.")

        elif direction_type == 'coordinates provided':
            match = re.search(r"(\w+?) is at (.*),(.*)", input)
            if match:
                id1, cord1, cord2 = match.groups()
                logger.debug(f"Type: {direction_type}, ID: {id1}, Coordinates: {cord1}, {cord2}")
                coordinate_dict[id1] = (int(cord1), int(cord2))

        elif direction_type == 'coordinates relative':
            match = re.search(r"(\w+) is (.*),(.*) from (\w+)", input)
            if match:
                id1, cord1_diff, cord2_diff, id2 = match.groups()
                logger.debug(f"Type: {direction_type}, ID: {id1}, Coordinate differences: {cord1_diff}, {cord2_diff}, Reference ID: {id2}")
                if id2 in coordinate_dict and coordinate_dict[id2] is not None:
                    coordinate_dict[id1] = (coordinate_dict[id2][0] + int(cord1_diff), coordinate_dict[id2][1] + int(cord2_diff))
                    logger.debug(f"Coordinates for {id1}: {coordinate_dict[id2][0] + int(cord1_diff)}, {coordinate_dict[id2][1] + int(cord2_diff)}")
                else:
                    logger.debug(f"{id2} not yet defined.")
                    coordinate_dict[id2] = None

        return coordinate_dict

def parse_instructions(input: str, coordinate_dict: dict) -> dict:

    if 'between' in input:
        coordinate_dict = update_coordinate_dict(input, coordinate_dict, 'between')
    elif 'is at' in input:
        coordinate_dict = update_coordinate_dict(input, coordinate_dict, 'coordinates provided')
    elif 'from' in input:
        coordinate_dict = update_coordinate_dict(input, coordinate_dict, 'coordinates relative')

    return coordinate_dict
            
def part1(day: int, debug: bool = False) -> dict:
    
    #set logging
    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    data = get_data(day=day, year=2026).splitlines()
    logger.debug(f"{data}")

    # find shovel
    shovel_instruction = [x for x in data if 'SHOVEL' in x][0]
    logger.debug(f"Shovel instruction: {shovel_instruction}")

    coordinate_dict = {}
    coordinate_dict = parse_instructions(shovel_instruction, coordinate_dict)

    while not coordinate_dict.get('SHOVEL'):
        for key in list(coordinate_dict.keys()):
            coordinates = coordinate_dict.get(key)
            # loop through all IDs without coordinates, and process instructions until shovel can be defined
            if coordinates is None:
                instruction = [x for x in data if key == x.split(maxsplit=1)[0]][0]
                logger.debug(f"Processing instruction for {key}: {instruction}")
                coordinate_dict = parse_instructions(instruction, coordinate_dict)

    logger.debug(f"Final coordinate dictionary: {coordinate_dict}")
    return coordinate_dict


if __name__ == "__main__":
        coordinate_dict = part1(day=7, debug=False)
        logger.info(f"*** Part 1 Solution: Shovel coordinates are {coordinate_dict.get('SHOVEL')} ***")
        