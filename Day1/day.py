import click


def part_1(input):
    counts = {}
    for line in input:
        id_num = int(line)
        if id_num not in counts:
            counts[id_num] = 1
        else:
            counts[id_num] += 1
    
    counts_2 = [(id_num, counts[id_num]) for id_num in counts]

    counts_2 = sorted(counts_2, key=lambda id_num: id_num[1], reverse=True)
    
    print(f'Top 3 IDs: {counts_2[:3]}')

    result = counts_2[0][0] * counts_2[1][0] * counts_2[2][0]

    print(f'Result: {result}')

def part_2(input):
    counts = {}
    for line in input:
        id_num = int(line)
        if id_num not in counts:
            counts[id_num] = 1
        else:
            counts[id_num] += 1
    
    counts_2 = [(id_num, counts[id_num]) for id_num in counts]

    counts_2 = sorted(counts_2, key=lambda id_num: id_num[1])
    
    print(f'Top 3 IDs: {counts_2[:3]}')

    result = counts_2[0][0] * counts_2[1][0] * counts_2[2][0]

    print(f'Result: {result}')

@click.command()
@click.option('-t', '--test', is_flag=True)
@click.option('-p2', is_flag=True)
def main(test:bool = False, p2:bool = True):
    if test:
        input = "sample.txt"
    else:
        input = "actual.txt" 
    
    with open(input, 'r') as infile:
        text = infile.readlines()

    if not p2:
        part_1(text)
    else:
        part_2(text)

if __name__ == '__main__':
    main()
