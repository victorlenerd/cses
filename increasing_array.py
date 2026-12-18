def increasing_array():
    n = int(input())
    arr = [int(x) for x in input().split(" ")]

    i = 0
    j = 1

    moves = 0

    while j < len(arr):
        if arr[i] > arr[j]:
            compliment = arr[i] - arr[j]
            moves += compliment
            arr[j] += compliment

        j += 1
        i += 1
        
    print(moves)

if __name__ == "__main__":
    increasing_array()