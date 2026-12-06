def eq_mid(n):
    arr = [1]*n + [0] + [1]*n
    size = len(arr)
    for i in range(size):
        left_sum = 0
        right_sum = 0
        for j in range(i):
            left_sum += arr[j]
        for k in range(i + 1, size):
            right_sum += arr[k]
        if left_sum == right_sum:
            return i
    return -1
n=int(input("enter n (try 5 or 6): "))
guess = input("what is eq_mid(" + str(n) + ")? ")
print("eq_mid(" + str(n) + ") = " + str(eq_mid(n)) + ", your guess was: " + guess)