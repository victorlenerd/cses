def walk(k, pairs, result):

    if len(pairs) == 0:
        return result

    for i in range(len(pairs)):

        p = pairs[i]

        if abs(k - p) > 1:

            remaining = pairs.copy()
            remaining.pop(i)

            answer = walk(p, remaining, result + [p])

            if answer is not None:
                return answer

    return None


if __name__ == "__main__":

    n = int(input())
    perms = []
    result = []

    while n >= 1:
        perms.append(n)
        next_digit = n - 1
        n = next_digit

    i = 0
    while i < len(perms):
        rest = perms.copy()
        rest.pop(i)
        walk_result = walk(perms[i], rest, [perms[i]])
        if walk_result != None and len(walk_result) == len(perms):
            result.append(walk_result)
        i+=1

    if len(result) == 0:
        print("NO SOLUTION")
    else:
        print(*result[0])
