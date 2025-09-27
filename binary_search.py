def binary_search(arr, target):
    arr.sort()
    i = 0
    j = len(arr) - 1
    while i <= j:
        m = (i + j) // 2
        if arr[m] == target:
            return m
        elif arr[m] < target:
            i = m + 1
        else:
            j = m - 1
    return -1
L = list(map(int, input().split()))
tar =int(input("Enter target value: "))
res = binary_search(L, tar)
if res != -1:
    print(tar,"target",res,"result index")
else:
    print(tar, "not found in the list")
