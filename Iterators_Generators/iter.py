string = 'Sandesh'
it = iter(string)
while True:
    try:
        chr1 = next(it)
        print(chr1)
    except StopIteration:
        break