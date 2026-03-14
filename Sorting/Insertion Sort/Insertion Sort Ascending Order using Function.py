def insertionSort(arr):
    n = len(arr)

    if n <= 1:
        return
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


n=int(input("Enter the number of elements in the list: "))
arr=[]
print("Enter the elements in the list: ")
for i in range(n):
    arr.append(int(input()))
insertionSort(arr)
print("The sorted list in ascending order is ",arr)