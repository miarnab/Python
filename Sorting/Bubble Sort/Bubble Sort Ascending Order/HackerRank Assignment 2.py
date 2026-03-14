n=int(input())
arr=list(map(int,input().split()))
total_swaps=0
total_passes=0
for i in range(n):
    swapped=False
    for j in range(n-i-1):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
            total_swaps=total_swaps+1
            swapped=True
    total_passes=total_passes+1
    if not swapped:
        break
print(total_swaps)
print(total_passes)
print(*arr)