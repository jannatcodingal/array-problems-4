def win_sum(n):
    arr = [0]*n + [1]*n
    size = len(arr)
    for i in range(size - n + 1):
        curr_sum = 0
        for j in range(i, i + n):
            curr_sum += arr[j]
        if curr_sum == n:
            return 1
    return -1
n=int(input("enter n (try 5 or 6): "))
guess=input("What is win_sum(" + str(n) + ")? ")
print(" Win_sum(" + str(n) + ") = " + str(win_sum(n)) + ", your guess was: " + guess)