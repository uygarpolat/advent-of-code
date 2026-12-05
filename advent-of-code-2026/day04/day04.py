def main():

    total1 = 0
    arr2 = []

    with open("input.txt", "r") as file:
        for line in file:
            arr = list(line.strip())
            arr2.extend(arr)

            def solve(local_arr: list):
                res = 0
                for length in range(1, len(local_arr) + 1):
                    slots = [None] * length
                    valid = True

                    for position, color in enumerate(local_arr):
                        if color == "?":
                            continue

                        slot = position % length

                        if slots[slot] is None:
                            slots[slot] = color
                        elif slots[slot] != color:
                            valid = False
                            break

                    if valid:
                        res += length
                        break

                return res

            total1 += solve(arr)

    print(total1)
    total2 = solve(arr2)
    print(total2)

if __name__ == "__main__":
    main()
