def repetitions(seq):
    start = 0
    end = 1

    gmax = 0
    lmax = 0

    if len(seq) == 1:
        print(1)
        return

    while start <= end:
        if seq[start] == seq[end]:
            end += 1
        else:
            start = end
            end += 1

        lmax = end - start
        gmax  = max(lmax, gmax)        

        if end == len(seq):
            break
    
    print(gmax)


if __name__ == "__main__":
    x = input()
    repetitions(x)