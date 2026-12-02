from loesungen.python.utils import input_processing

WAYPOINTS: str = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
TEST_PROGRAM: str = "vvvvvv"
PROGRAM: str = input_processing.InputReader().read_input("E:\\git\\advent_of_code\\input_2026\\02.txt")[0]


def main():
    curr_pos: int = 0
    steps: int = 0

    for command in PROGRAM:
        command_steps: int = count_steps_to_next_waypoint(curr_pos, command)
        steps += command_steps
        curr_pos = (curr_pos + command_steps) % len(WAYPOINTS)

    print(f"Part 1: {steps}")


def count_steps_to_next_waypoint(curr_pos: int, command: str) -> int:
    steps: int = 0
    while True:
        curr_pos = (curr_pos + 1) % len(WAYPOINTS)
        steps += 1

        if WAYPOINTS[curr_pos] == command:
            break
    return steps


if __name__ == "__main__":
    main()
