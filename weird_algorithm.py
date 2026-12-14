# X = n
# Check if x is odd 
# 
# While x != 1
# If the number is odd apply odd rules X
# If the number is even apply even rules to X


def weird_algorithm():
    n = int(input())
    x = n
    
    while True:
        print(x, end=" ")

        if x == 1:
            break

        rm = x % 2

        if rm == 0:
            x = x // 2
        else:
            x = x * 3 + 1

weird_algorithm()