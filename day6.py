import logging
from collections import defaultdict

from aocd import get_data

logger = logging.getLogger(__name__)

def process_instructions(input: str) -> list:

    # split into light ID and connections
    light_id, connection_list = input.split('-')
    connection_list = [int(x) for x in connection_list.split(',')]

    # get all possible combinations as list of tuples
    connections = [(int(light_id), x) for x in connection_list]
    connections.extend([(x, int(light_id)) for x in connection_list])

    logger.debug(f"input {input}, Connections: {connections}")
    return connections

def update_light_list(light_ids: list, connections: dict, type: str = 'Other', keys_with_connections: list = None) -> list:

    if type == 'Edges':
        logger.debug("Processing edges...")
        keys_with_connections = [k for k, v in connections.items() if len(v) < 4]
        light_ids = [x for x in light_ids if x not in keys_with_connections]
        return light_ids, keys_with_connections
    else:
        logger.debug("Processing other connections...")
        if keys_with_connections is None:
            raise ValueError("keys_with_connections must be provided for type 'Other'.")
        # check for the current set of keys in the connections values, and remove those keys from the light_ids list
        keys_with_connections_update = [k for k, v in connections.items() if list(set(v) & set(keys_with_connections))]
        light_ids = [x for x in light_ids if x not in keys_with_connections_update]
        logger.debug(f"Keys removed: {len(keys_with_connections_update)}, Remaining Keys: {len(light_ids)}")
        return light_ids, keys_with_connections_update

def part1(day: int, debug: bool = False) -> int:
    
    #set logging
    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    data = get_data(day=day, year=2026).splitlines()
    logger.debug(f"{data}")

    # process input into tuples of all connections
    all_connections = [] 
    for x in data:
        all_connections.extend(process_instructions(x))

    # create dictionary of connections based on each light ID
    connections_dict = defaultdict(list)
    for k, v in all_connections:
        connections_dict[k].append(v)
    logger.debug(f"Connections Dictionary: {connections_dict}")

    # decrement list of IDs based on number of connections until only center left, starting with edges (<4 connections)
    light_ids = list(connections_dict.keys())
    light_ids, keys_with_connections = update_light_list(light_ids, connections_dict, 'Edges')
    while len(light_ids) > 1:
        light_ids, keys_with_connections = update_light_list(light_ids, connections_dict, 'Other', keys_with_connections)

    return light_ids[0]

if __name__ == "__main__":
        part1_solution = part1(day=6, debug=True)
        logger.info(f"*** Part 1 Solution: {part1_solution} ***")