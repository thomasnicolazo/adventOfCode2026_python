def part1():
    crates = {}
    with open("day1.txt",'r') as file:
        while (i := file.readline().strip('\n')) != '' :
            if int(i) not in crates.keys():
                crates[int(i)] = 1
            else:
                crates[int(i)] += 1
    top_crates =  sorted(crates.items(), key=lambda x: x[1],reverse=True)
    print(top_crates)
    res = 1
    for i in top_crates[:3] :
        res *=  next(iter(i))
    print(res)

def part2():
    crates = {}
    with open("day1.txt",'r') as file:
        while (i := file.readline().strip('\n')) != '' :
            if int(i) not in crates.keys():
                crates[int(i)] = 1
            else:
                crates[int(i)] += 1
    top_crates =  sorted(crates.items(), key=lambda x: x[1],reverse=False)
    print(top_crates)
    res = 1
    for i in top_crates[:3] :
        res *=  next(iter(i))
    print(res)


def main():
    part1()
    part2()

main()
