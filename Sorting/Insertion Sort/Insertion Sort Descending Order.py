n=int(input("Enter the number of elements in the list: "))
arr=[]
if n<=1:
    print("The list contains only 1 element")
print("Enter the elements in the list: ")
for i in range(n):
    arr.append(int(input()))
    key = arr[i]
    j = i - 1
    while j >= 0 and key > arr[j]:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print("The sorted list in descending order is ",arr)