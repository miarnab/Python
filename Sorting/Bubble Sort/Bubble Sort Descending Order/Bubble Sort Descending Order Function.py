def bubblesortdesc(arr):
    n = len(arr)
    t=0
    for i in range(n):
        for j in range(n):
            if arr[i] > arr[j]:
                t=arr[i]
                arr[i]=arr[j]
                arr[j]=t
    return arr
n=int(input("Enter the number of elements: "))
arr=[]
print("Enter the elements of the list: ")
for i in range(n):
   arr.append(int(input()))
result=bubblesortdesc(arr)
print("Sorted list: ")
for i in range(n):
    print(result[i])