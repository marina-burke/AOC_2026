import logging
from collections import Counter

from aocd import get_data

logger = logging.getLogger(__name__)

def problem1(day: int, debug: bool = False) -> int:
    
    #set logging
    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    data = list(get_data(day=day, year=2026))
    pattern = ['r','o','y','g','b','v']

    # loop through data and set next waypoint location, incrementing counter
    counter=0
    current_loc = 0
    for val in data:
        waypoint_loc = pattern.index(val)
        if waypoint_loc > current_loc:
            counter += (waypoint_loc - current_loc)
        else:
            counter += (len(pattern) - (current_loc - waypoint_loc))
        logger.debug(f"Current val {pattern[current_loc]}, waypoint val {pattern[waypoint_loc]}, Counter {counter}.")
        
        # update location
        current_loc = waypoint_loc

    logger.info(f"*** PROBLEM 1 FINAL TOTAL: {counter} ***")
    return counter


def problem2(day: int, debug: bool = True) -> int:
    
    #set logging
    if debug:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)

    # import data
    data = list(get_data(day=day, year=2026))
   
    # set starting points and count number of letters in input
    pattern = ['r','o','y','g','b','v']
    counter = 0
    current_val = 'r'
    input_vals = Counter(data)
    available_waypoints = list(input_vals)

    while available_waypoints:

        # re-arrange pattern and create dictionary of points
        index = pattern.index(current_val)+1
        order = pattern[index:] + pattern[:index]
        full_distance_dict = dict(zip(order, list(range(1,len(order)+1))))
        available_distances = {k: full_distance_dict[k] for k in available_waypoints if k in full_distance_dict}
        logger.debug(f"current val: {current_val}")
        logger.debug(f"available waypoints: {available_waypoints}")
        logger.debug(f"available distances: {available_distances}")
        
        # get max distance and associated value
        next_val = max(available_distances, key=available_distances.get)
        top_distance = available_distances[next_val]
        logger.debug(f"max distance {top_distance} - val {next_val} - nums {input_vals[next_val]}")

        # add to counter, remove from available waypoints, and set current value
        counter += (top_distance + ((input_vals[next_val]-1) * 6)) # add top distance first, then 6 for every full loop
        current_val = next_val
        available_waypoints.remove(next_val)
        logger.debug(f"Counter: {counter}")
    
    logger.info(f"*** PROBLEM 2 FINAL TOTAL: {counter} ***")
    
    return counter

if __name__ == "__main__":
    problem1(day=2)
    problem2(day=2)
