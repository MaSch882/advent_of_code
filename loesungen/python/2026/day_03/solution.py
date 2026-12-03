from loesungen.python.utils import input_processing

INPUT: list[str] = input_processing.InputReader().read_input("E:\\git\\advent_of_code\\input_2026\\03.txt")


def main() -> None:
    print(f"part 1: {count_all_squares()}")


def count_all_squares():
    max_index: int = len(INPUT)
    squares: int = 0
    for x in range(max_index):
        for y in range(max_index):
            if INPUT[x][y] != "#":
                continue
            for dim in range(1, max_index):
                if is_square(x, y, dim):
                    squares += 1
    return squares


def is_square(x: int, y: int, dim: int) -> bool:
    max_index: int = len(INPUT)
    if x + dim >= max_index or y + dim >= max_index:
        return False
    if INPUT[x + dim][y] != "#":
        return False
    if INPUT[x][y + dim] != "#":
        return False
    if INPUT[x + dim][y + dim] != "#":
        return False
    return True


if __name__ == "__main__":
    main()
