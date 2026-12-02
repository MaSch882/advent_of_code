from loesungen.python.utils import input_processing

reader: input_processing.InputReader = input_processing.InputReader()

def main():
    input: list[int] = [int(x) for x in reader.read_input("E:\\git\\advent_of_code\\input_2026\\01.txt")]
    hashmap: dict[int, int] = {}
    for item in input:
        if item not in hashmap:
            hashmap[item] = 1
        else:
            hashmap[item] += 1
    sorted_hashmap: dict[int, int] = dict(sorted(hashmap.items(), key=lambda item: item[1], reverse=True))

    product_highest: int = 1
    for i in range(0, 3):
        product_highest *= list(sorted_hashmap.keys())[i]

    product_lowest: int = 1
    for i in range(1, 4):
        product_lowest *= list(sorted_hashmap.keys())[-i]

    print(f"part 1: {product_highest}")
    print(f"part 2: {product_lowest}")
    print(product_lowest)

if __name__ == "__main__":
    main()