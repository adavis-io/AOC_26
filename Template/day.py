import click


def part_1(input):
    pass

def part_2(input):
    pass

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
