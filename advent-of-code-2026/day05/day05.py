from itertools import product
from collections import deque

def main():

    def r1(num: int):
        return int(str(num).replace('0', '4'))
    
    def r2(num: int):
        return num // 2
    
    def r3(num: int):
        return int(format(num, "o"))
    
    def r4(num: int):
        return num * 10 + 8
    
    def r5(num: int):
        return num * 7
    
    def r6(num: int):
        return int(str(num).replace('1', '9'))
    
    def r7(num: int):
        return num * 6

    def r8(num: int):
        return num // 10
    
    def r9(num: int):
        return num * 10 + 9

    funcs = [r1, r2, r3, r4, r5, r6, r7, r8, r9]
    my_set = set()

    for f1, f2, f3 in product(funcs, repeat=3):
        x = f3(f2(f1(0)))
        my_set.add(x)

    print(sum(my_set))

    my_set.clear()
    queue = deque([0])

    while queue:
        x = queue.pop()
        for f in funcs:
            y = f(x)
            if y < 10000 and y not in my_set:
                queue.append(y)
                my_set.add(y)

    print(sum(my_set))

if __name__ == "__main__":
    main()
