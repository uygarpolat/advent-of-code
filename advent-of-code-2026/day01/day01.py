from collections import defaultdict
from heapq import nlargest, nsmallest
from math import prod

def main():
    my_dict = defaultdict(int)
    item_count_per_shoddy_elf_memory = 3

    with open("input.txt", "r") as file:
            for line in file:
                my_dict[int(line)] += 1

    result_1 = nlargest(item_count_per_shoddy_elf_memory, my_dict, key=my_dict.get)
    result_2 = nsmallest(item_count_per_shoddy_elf_memory, my_dict, key=my_dict.get)

    print(prod(result_1))
    print(prod(result_2))

if __name__ == "__main__":
	main()
