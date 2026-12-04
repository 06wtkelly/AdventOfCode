from typing import List, Tuple
from collections import Counter
import sys

def read_file_into_array(filename: str) -> List[str]:
    as_list = []
    with open(filename, "r") as file:
        as_list = list(file.readline().strip("\n"))
    return as_list

def convert(waypoint: str) -> int:
    match waypoint:
        case "r": return 0
        case "o": return 1
        case "y": return 2
        case "g": return 3
        case "b": return 4
        case "v": return 5
    
    raise ValueError("Error: Invalid waypoint letter in puzzle input!")

def get_delta(curr: int, nxt: int) -> int:
    if curr < nxt:
        return nxt - curr
    return (nxt + 6) - curr

def part1(waypoints: List[str]) -> None:
    """ 'Waypoints appear in a repeating pattern of six colors:
        red (r), orange (o), yellow (y), green (y), blue (b), violet (v).

        So only need to count distances within the pattern.
        i.e. if on red (index 0) to next red is a full loop (+6)
    """
    distance: int = 0
    curr: int = 0 # NOTE: Always start on red (r : 0)
    for _, nxt_waypoint in enumerate(waypoints):
        nxt: int = convert(nxt_waypoint)
        distance += get_delta(curr, nxt)
        curr = nxt

    print(f"Distance: {distance}")

# --------------------------------------------------------------------------- #

def encode(value: int) -> str:
    match value:
        case 0: return "r"
        case 1: return "o"
        case 2: return "y"
        case 3: return "g"
        case 4: return "b"
        case 5: return "v"
    
    raise ValueError("Error: Invalid value for waypoint!")

def previous(waypoint: str) -> str:
    match waypoint:
        case "r": return "v"
        case "o": return "r"
        case "y": return "o"
        case "g": return "y"
        case "b": return "g"
        case "v": return "b"

def pick_next_waypoint_colour(start: str, counter: Counter) -> str:
    if counter[start] > 0:
        counter[start] -= 1
        return start

    curr = previous(start)
    while start != curr:
        if counter[curr] > 0:
            counter[curr] -= 1
            return curr

        curr = previous(curr)

    return ""

def part2(waypoints: List[str]) -> None:
    """ 'Always get the instruction that would cause the furthest move'
    So always try to move 6, then 5, 4.. etc. out of available moves.

    What i can do is store a count of all waypoints in the input.
    Accounting for starting.

    And then always grab from the same key until run-out. If run-out
    grab from the key previous (i.e. r runs out, go to 5v etc).


    After thought reading the reddit.
    We can just sort the original input. R -> V then work backwards.
    And then we can use part 1's solution. This is stupidly simple.
    Because we always get the largest move, by either moving to the same
    waypoint color, or the one just passed (ie. the previous colour in the
    repeating pattern, r>v, v>b, b>g... etc)
    AND THEN: as we read the input in, we convert them to their numerical
    values? and then do math of 6 + (from - to) % 6.
    """

    counter: Counter = Counter(waypoints)

    total_distance: int = 0
    # NOTE: We start with "r" as we want an initial move that takes us further.
    # After "r" next further is "v", so we've created this grouping pattern

    curr = "r"  
    rearranged: List[str] = []

    while True:
        nxt = pick_next_waypoint_colour(curr, counter)
        if nxt == "":
            break

        distance = get_delta(convert(curr), convert(nxt))
        # print(f"{curr}>{nxt} -> {distance}")
        curr = nxt
        total_distance += distance
        rearranged.append(nxt)
        
    # print(f"Original: {"".join(waypoints)}")
    # print(f"Rearrange: {"".join(rearranged)}")
    print(f"Distance: {total_distance}")

# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    args = sys.argv[1:]
    
    if len(args) != 2 or args[0] not in ["1", "2"]:
        print(f"Usage: python3 main.py (1|2) filename[no .txt]")
    elif args[0] == "1":
        part1(read_file_into_array(args[1] + ".txt"))
    elif args[0] == "2":
        part2(read_file_into_array(args[1] + ".txt"))
