def missing_number():
    n = int(input())
    seq = [int(x) for x in (input()).split(" ")]
    sum = 0
    
    i = 1
    while i <= n:
        sum += i
        i += 1

    for s in seq:
        sum -= s

    print(sum)


if __name__ == "__main__":
    missing_number()