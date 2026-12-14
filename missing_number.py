def missing_number():
    n = int(input())
    seq = str(input())

    seq_split = [int(x) for x in seq.split(" ")]
    hash = {}
    result = None

    for x in seq_split:
        hash[x] = x

    for i in range(n):
        key = i + 1
        if key not in hash:
            result = key

    print(result)

missing_number()