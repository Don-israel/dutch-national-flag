def sort012(arr):
    low = 0            # pointer to keep track of where 0 should go
    mid = 0            # pointer to scan the array
    high = len(arr) - 1  # pointer to keep track of where 2 should go

    while mid <= high:
        if arr[mid] == 0:
            # swap the value at low and mid
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1

        elif arr[mid] == 1:
            # just move ahead, 1 is already in the middle
            mid += 1

        else:  # arr[mid] == 2
            # swap the value at mid and high
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1

    return arr
