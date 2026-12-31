def part1():
    sequence = list("roygbv")
    with open("day2.txt",'r') as f:
        program = f.readlines()
        program = program[0].strip()
        distance = 0
        save_pos = 0
        for i in program:
            pos = sequence.index(i)
            if pos > save_pos:
                distance += pos - save_pos
            else:
                distance += pos - save_pos + 6
            save_pos = pos
        print(distance)


def part2():
    sequence = list("oygbvr")
    with open("day2.txt",'r') as f:
        program = f.readlines()
        program = program[0].strip()
        program = sorted(program,key= lambda x: sequence.index(x),reverse=True)
        program.pop(program.index('r'))
        program.insert(0,'r')
        distance = 0
        save_pos = 0
        for i in program:
            pos = sequence.index(i)
            if pos > save_pos:
                distance += pos - save_pos
            else:
                distance += pos - save_pos + 6
            save_pos = pos
        print(distance + 1)# because the ring was shifted to 1

def main():
    part1()
    part2()

main()
