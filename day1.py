from collections import Counter

from aocd import get_data


def main(day: int, order_type: str) -> int:
    
    data = get_data(day=day, year=2026).splitlines()

    if order_type == 'most common':
        items = Counter(data).most_common()[:3]
    elif order_type == 'least common':
        items = Counter(data).most_common()[-3:]
    else:
        raise ValueError(f"Invalid type: {order_type}")
    
    print(f"Items: {items}")
    multiplied = [int(x[0]) for x in items]

    result = 1
    for x in multiplied:
        result *= x
    print(f"Response for {order_type}: {result}")
    return result

if __name__ == "__main__":
    result1 = main(day=1, order_type='most common')
    result2 = main(day=1, order_type='least common') 