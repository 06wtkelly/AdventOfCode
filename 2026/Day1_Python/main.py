from dataclasses import dataclass, field
from typing import Dict, List, TextIO
from math import prod
import sys

MAX_COMMON_IDS: int = 3

@dataclass(order=True)
class ItemCounter:
    itemId: int = field(compare=False) # Ignored during comparison
    frequency: int

def count_input(file: TextIO) -> Dict[int, int]:
    num_map = {}

    while key := file.readline():
        key = int(key)
        frequency = num_map.get(key, 0) + 1
        num_map[key] = frequency

    return num_map

def to_freq_list(shed_map: Dict[int, int]) -> List[ItemCounter]:
    freq_list: List[ItemCounter] = []

    for itemId, frequency in shed_map.items():
        freq_list.append(ItemCounter(itemId, frequency))

    return freq_list

def part1(filename: str) -> None:
    with open(filename, "r") as file:
        shed_map: Dict[int, int] = count_input(file)
        freq_array: List[ItemCounter] = to_freq_list(shed_map)
        sorted_array: List[ItemCounter] = sorted(freq_array, reverse=True) # NOTE: True for highest frequency first
        result: int = prod(item.itemId for item in sorted_array[:3])
        print(f"{result}")

def part2(filename: str) -> None:
    with open(filename, "r") as file:
        shed_map: Dict[int, int] = count_input(file)
        freq_array: List[ItemCounter] = to_freq_list(shed_map)
        sorted_array: List[ItemCounter] = sorted(freq_array, reverse=False) # NOTE: False for lowest frequency first
        result: int = prod(item.itemId for item in sorted_array[:3])
        print(f"{result}")


if __name__ == "__main__":
    args = sys.argv[1:]
    
    if len(args) != 2:
        print(f"Usage: python3 main.py (1|2) filename")
    elif args[0] == "1":
        part1(args[1])
    elif args[0] == "2":
        part2(args[1])
    else:
        print(f"Usage: python3 main.py (1|2) filename")
